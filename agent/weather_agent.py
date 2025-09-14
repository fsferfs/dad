from __future__ import annotations

import json
import time
from dataclasses import dataclass
from typing import Any, Dict, Optional

import requests


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = (
    "https://api.open-meteo.com/v1/forecast"
)


class WeatherAgentError(Exception):
    pass


@dataclass
class Location:
    name: str
    latitude: float
    longitude: float
    country: Optional[str] = None
    timezone: Optional[str] = None


class WeatherAgent:
    """A simple agent to query current weather for a city using Open-Meteo APIs."""

    def __init__(self, request_timeout_seconds: int = 10, max_retries: int = 2):
        self.request_timeout_seconds = request_timeout_seconds
        self.max_retries = max_retries

    def _http_get(self, url: str, params: Dict[str, Any]) -> Dict[str, Any]:
        last_error: Optional[Exception] = None
        for attempt_index in range(self.max_retries + 1):
            try:
                response = requests.get(url, params=params, timeout=self.request_timeout_seconds)
                response.raise_for_status()
                return response.json()
            except Exception as error:  # noqa: BLE001 - handled explicitly below
                last_error = error
                if attempt_index < self.max_retries:
                    time.sleep(0.4 * (attempt_index + 1))
                else:
                    break
        raise WeatherAgentError(f"HTTP 请求失败: {last_error}")

    def geocode_city(self, city_name: str) -> Location:
        if not city_name or not city_name.strip():
            raise WeatherAgentError("城市名称不能为空")

        params = {
            "name": city_name,
            "count": 10,
            "language": "zh",
            "format": "json",
        }
        data = self._http_get(GEOCODING_URL, params)
        results = data.get("results") or []

        # 如果初次未命中，尝试“添加/移除 市 后缀”和常见直辖市英文名重试
        normalized = city_name.strip()
        without_suffix = normalized[:-1] if normalized.endswith("市") else normalized
        with_suffix = without_suffix + "市"
        municipality_en_map: Dict[str, str] = {
            "北京": "Beijing",
            "天津": "Tianjin",
            "上海": "Shanghai",
            "重庆": "Chongqing",
        }

        if not results:
            for alt in [with_suffix, without_suffix, municipality_en_map.get(without_suffix)]:
                if not alt or alt == normalized:
                    continue
                retry_params = {
                    "name": alt,
                    "count": 10,
                    "language": "zh",
                    "format": "json",
                }
                try:
                    data = self._http_get(GEOCODING_URL, retry_params)
                    alt_results = data.get("results") or []
                    if alt_results:
                        results = alt_results
                        break
                except Exception:
                    continue

        if not results:
            raise WeatherAgentError(f"未找到城市: {city_name}")

        # 选择最合适的候选：
        # 1) 优先中国境内 (country_code == CN)
        # 2) 名称与输入完全相同，或等同于去掉/添加“市”的形式
        # 3) 省级行政区匹配（如 admin1 == 天津市/北京市）
        # 4) 人口最大
        # 直辖市更高优先级
        municipalities = {"北京", "天津", "上海", "重庆"}

        def score(item: Dict[str, Any]) -> tuple[int, int, int, int, int]:
            country_score = 1 if (item.get("country_code") == "CN") else 0
            name_val = item.get("name") or ""
            exact_name_score = 1 if (name_val == normalized or name_val == with_suffix or name_val == without_suffix) else 0
            admin1_val = (item.get("admin1") or "")
            admin1_score = 1 if (admin1_val in {normalized, with_suffix}) else 0
            municipal_score = 1 if (without_suffix in municipalities and (name_val in {normalized, with_suffix, without_suffix} or admin1_val in {normalized, with_suffix})) else 0
            population = int(item.get("population") or 0)
            # 排序为降序，因此返回各项本身作为分数
            return (
                country_score,
                exact_name_score,
                admin1_score,
                municipal_score,
                population,
            )

        # 排序：按上述分数降序
        ranked = sorted(results, key=score, reverse=True)
        top = ranked[0]
        return Location(
            name=top.get("name") or city_name,
            latitude=float(top["latitude"]),
            longitude=float(top["longitude"]),
            country=top.get("country"),
            timezone=top.get("timezone"),
        )

    def get_current_weather(self, latitude: float, longitude: float, timezone: Optional[str] = None) -> Dict[str, Any]:
        params: Dict[str, Any] = {
            "latitude": latitude,
            "longitude": longitude,
            "current": ",".join(
                [
                    "temperature_2m",
                    "relative_humidity_2m",
                    "apparent_temperature",
                    "wind_speed_10m",
                    "weather_code",
                ]
            ),
            "timezone": timezone or "auto",
        }
        data = self._http_get(FORECAST_URL, params)
        return data

    def query(self, city_name: str) -> Dict[str, Any]:
        location = self.geocode_city(city_name)
        weather_data = self.get_current_weather(location.latitude, location.longitude, location.timezone)
        return {
            "location": {
                "name": location.name,
                "country": location.country,
                "latitude": location.latitude,
                "longitude": location.longitude,
                "timezone": location.timezone,
            },
            "current": self._extract_current(weather_data),
            "raw": weather_data,
        }

    @staticmethod
    def _extract_current(api_data: Dict[str, Any]) -> Dict[str, Any]:
        current = api_data.get("current") or {}
        values = current.get("values") or current  # support possible variants
        code = values.get("weather_code")
        return {
            "time": current.get("time"),
            "temperature_2m": values.get("temperature_2m"),
            "relative_humidity_2m": values.get("relative_humidity_2m"),
            "apparent_temperature": values.get("apparent_temperature"),
            "wind_speed_10m": values.get("wind_speed_10m"),
            "weather_code": code,
            "weather_text": weather_code_to_text(code),
        }

    def format_human_readable(self, result: Dict[str, Any]) -> str:
        loc = result.get("location", {})
        cur = result.get("current", {})
        parts = [
            f"城市: {loc.get('name')} ({loc.get('country')})",
            f"坐标: {loc.get('latitude')}, {loc.get('longitude')}  时区: {loc.get('timezone')}",
            "",
            f"观测时间: {cur.get('time')}",
            f"天气: {cur.get('weather_text')} (代码: {cur.get('weather_code')})",
            f"气温: {cur.get('temperature_2m')}°C  体感: {cur.get('apparent_temperature')}°C",
            f"相对湿度: {cur.get('relative_humidity_2m')}%  风速: {cur.get('wind_speed_10m')} m/s",
        ]
        return "\n".join(parts)


def weather_code_to_text(code: Optional[int]) -> str:
    mapping: Dict[int, str] = {
        0: "晴朗",
        1: "基本晴朗",
        2: "多云",
        3: "阴",
        45: "雾",
        48: "霜雾",
        51: "小毛毛雨",
        53: "中毛毛雨",
        55: "大毛毛雨",
        56: "小冻毛毛雨",
        57: "大冻毛毛雨",
        61: "小雨",
        63: "中雨",
        65: "大雨",
        66: "小冻雨",
        67: "大冻雨",
        71: "小雪",
        73: "中雪",
        75: "大雪",
        77: "霰",
        80: "小阵雨",
        81: "中阵雨",
        82: "大阵雨",
        85: "小阵雪",
        86: "大阵雪",
        95: "雷暴",
        96: "雷暴伴小冰雹",
        99: "雷暴伴大冰雹",
    }
    if code is None:
        return "未知"
    return mapping.get(int(code), f"未知({code})")


def main_demo() -> None:
    agent = WeatherAgent()
    try:
        result = agent.query("上海")
        print(agent.format_human_readable(result))
    except WeatherAgentError as e:
        print(f"查询失败: {e}")


if __name__ == "__main__":
    main_demo()


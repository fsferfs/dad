from __future__ import annotations

import mcp.types as types
from mcp.server.fastmcp import FastMCP


mcp = FastMCP("天气代理服务")

@mcp.resource("weather://current/{city}")
async def get_weather(city: str) -> str:
    """获取指定城市的当前天气信息"""
    from weather_agent import WeatherAgent

    agent = WeatherAgent()
    try:
        result = agent.query(city)
        return f"城市: {result.get('location', city)}\n当前天气: {result.get('current', '无数据')}"
    except Exception as e:
        return f"获取天气信息失败: {str(e)}"


@mcp.tool()
async def query_weather(city: str) -> str:
    """查询指定城市的天气信息

    Args:
        city: 城市名称（中文或英文）

    Returns:
        天气信息字符串
    """
    from weather_agent import WeatherAgent

    agent = WeatherAgent()
    try:
        result = agent.query(city)
        location = result.get('location', city)
        current = result.get('current', {})

        if isinstance(current, dict):
            temp = current.get('temperature', '未知')
            condition = current.get('condition', '未知')
            humidity = current.get('humidity', '未知')
            wind = current.get('wind_speed', '未知')

            return f"""
城市: {location}
温度: {temp}
天气状况: {condition}
湿度: {humidity}
风速: {wind}
            """.strip()
        else:
            return f"城市: {location}\n天气: {current}"

    except Exception as e:
        return f"查询失败: {str(e)}"


if __name__ == "__main__":
    import asyncio
    asyncio.run(mcp.run())
from __future__ import annotations

import argparse
import sys

from weather_agent import WeatherAgent, WeatherAgentError


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="查询城市当前天气（Open-Meteo）")
    parser.add_argument(
        "--city",
        type=str,
        required=True,
        help="城市名称，如: 上海 / Beijing / Tokyo",
    )
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    agent = WeatherAgent()
    try:
        result = agent.query(args.city)
        print(agent.format_human_readable(result))
        return 0
    except WeatherAgentError as error:
        print(f"查询失败: {error}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))


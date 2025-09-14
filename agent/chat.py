from __future__ import annotations

import argparse
import sys
from typing import Optional

from weather_agent import WeatherAgent, WeatherAgentError
from memory import load_memory, get_default_city, set_default_city


HELP_TEXT = (
    "指令示例:\n"
    "- 直接提问: 北京现在天气怎么样\n"
    "- 设置默认城市: 城市=上海  或  set city 上海\n"
    "- 查询默认城市: 天气/现在天气\n"
    "- 清除默认城市: 清除城市 / unset city\n"
    "- 退出: 退出/quit/exit\n"
)


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="对话式天气查询 (Open-Meteo)")
    parser.add_argument(
        "--once",
        type=str,
        required=False,
        help="单次问句，直接输出答案后退出。如: --once '北京天气'",
    )
    return parser.parse_args(argv)


def _extract_city_candidates(text: str) -> list[str]:
    raw = text.strip()
    if not raw:
        return []

    # 去除常见问句后缀/关键词
    remove_phrases = [
        "现在天气怎么样",
        "天气怎么样",
        "天气如何",
        "现在天气如何",
        "现在天气",
        "天气",
        "现在",
        "如何",
        "怎么样",
        "?",
        "？",
    ]
    cleaned = raw
    for phrase in remove_phrases:
        cleaned = cleaned.replace(phrase, "")
    cleaned = cleaned.strip()

    # 中文场景下通常整句剩下的就是地名；英文/多词用空格拆分取前几项尝试
    candidates: list[str] = []
    if cleaned:
        candidates.append(cleaned)
        # 同时尝试用空格切分，逐步缩短
        parts = cleaned.split()
        for i in range(1, len(parts)):
            candidates.append(" ".join(parts[: len(parts) - i]))
    return [c for c in dict.fromkeys([c.strip() for c in candidates if c.strip()])]


def try_infer_city_from_text(text: str, agent: WeatherAgent) -> Optional[str]:
    # 简单启发：
    # 1) 如果包含“城市=xxx”或“set city xxx”，提取 xxx
    lowered = text.strip().lower()
    if lowered.startswith("set city "):
        return text.strip()[len("set city "):].strip()
    if text.startswith("城市="):
        return text.split("=", 1)[1].strip()

    # 2) 先对文本进行简易解析，提取可能的城市候选并逐一尝试
    for candidate in _extract_city_candidates(text):
        try:
            loc = agent.geocode_city(candidate)
            return loc.name
        except Exception:
            continue
    # 3) 兜底：直接把整句作为地名尝试一次
    try:
        loc = agent.geocode_city(text.strip())
        return loc.name
    except Exception:
        return None


def answer(query_text: str, agent: WeatherAgent, default_city: Optional[str]) -> tuple[str, Optional[str]]:
    # 返回 (答复文本, 更新后的默认城市)
    # 优先：从文本推断城市；其次：用默认城市；否则：请用户明确城市
    inferred_city = try_infer_city_from_text(query_text, agent)
    if inferred_city:
        try:
            result = agent.query(inferred_city)
            return agent.format_human_readable(result), inferred_city
        except WeatherAgentError as error:
            return f"查询失败：{error}", default_city

    # 语义上像命令的若干别名
    cleaned = query_text.strip().lower()
    if cleaned in {"帮助", "help", "?"}:
        return HELP_TEXT, default_city
    if cleaned in {"退出", "quit", "exit"}:
        return "exit", default_city

    if default_city:
        try:
            result = agent.query(default_city)
            return agent.format_human_readable(result), default_city
        except WeatherAgentError as error:
            return f"查询失败：{error}", default_city

    # 无法确定城市
    return "我需要知道你想查询的城市。如：北京现在天气怎么样，或先发送“城市=上海”设置默认城市。", default_city


def run_once(text: str) -> int:
    agent = WeatherAgent()
    reply, _ = answer(text, agent, None)
    if reply == "exit":
        return 0
    print(reply)
    return 0


def run_chat() -> int:
    agent = WeatherAgent()
    # 加载记忆中的默认城市
    memory_store = load_memory()
    default_city: Optional[str] = get_default_city(memory_store)
    print("已进入对话模式。输入‘帮助’查看用法，输入‘退出’结束。")
    while True:
        try:
            user_text = input(">> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not user_text:
            continue

        # 支持清除默认城市
        lowered = user_text.strip().lower()
        if lowered in {"清除城市", "unset city", "clear city"}:
            default_city = None
            set_default_city(None, memory_store)
            print("已清除默认城市。")
            continue

        reply, updated_city = answer(user_text, agent, default_city)
        if updated_city is not None and updated_city != default_city:
            default_city = updated_city
            # 保存最新默认城市到记忆
            set_default_city(default_city, memory_store)
        if reply == "exit":
            break
        print(reply)

    return 0


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    if args.once:
        return run_once(args.once)
    return run_chat()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))


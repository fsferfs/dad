from __future__ import annotations

import json
import os
from typing import Any, Dict, Optional


DEFAULT_MEMORY_FILEPATH = os.path.join(os.path.dirname(__file__), "memory.json")


def load_memory(filepath: Optional[str] = None) -> Dict[str, Any]:
    path = filepath or DEFAULT_MEMORY_FILEPATH
    if not os.path.exists(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, dict):
                return data
            return {}
    except Exception:
        return {}


def save_memory(data: Dict[str, Any], filepath: Optional[str] = None) -> None:
    path = filepath or DEFAULT_MEMORY_FILEPATH
    directory = os.path.dirname(path)
    if directory and not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def get_default_city(memory: Optional[Dict[str, Any]] = None) -> Optional[str]:
    store = memory if memory is not None else load_memory()
    value = store.get("default_city")
    return value if isinstance(value, str) and value.strip() else None


def set_default_city(city: Optional[str], memory: Optional[Dict[str, Any]] = None, filepath: Optional[str] = None) -> None:
    store = memory if memory is not None else load_memory(filepath)
    if city and city.strip():
        store["default_city"] = city.strip()
    else:
        # Remove the key if city is empty/None
        if "default_city" in store:
            del store["default_city"]
    save_memory(store, filepath)


from typing import Any

import requests


def fetch_users(url: str) -> list[dict[str, Any]]:
    """Загружает список пользователей по HTTP и возвращает JSON."""
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data: list[dict[str, Any]] = response.json()
    return data

"""Генератор тестовых данных для мобильного тестирования.

Собирает: профили устройств (вьюпорт, DPR, UA, touch), языковые локали,
сетевые профили и мобильные телефоны для форм чекаута.
Только stdlib, фиксированный seed — данные воспроизводимы.

Запуск:
    python generate_mobile_data.py
"""

import json
import random
from pathlib import Path

ARTIFACTS = Path(__file__).parent / "artifacts"

BASE_PROFILES = [
    {
        "id": "iphone-12",
        "name": "iPhone 12",
        "os": "iOS 17.4",
        "width": 390,
        "height": 844,
        "dpr": 3,
        "touch": True,
        "ua": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Mobile/15E148 Safari/604.1",
    },
    {
        "id": "iphone-se",
        "name": "iPhone SE",
        "os": "iOS 16.6",
        "width": 375,
        "height": 667,
        "dpr": 2,
        "touch": True,
        "ua": "Mozilla/5.0 (iPhone; CPU iPhone OS 16_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1",
    },
    {
        "id": "pixel-7",
        "name": "Pixel 7",
        "os": "Android 14",
        "width": 412,
        "height": 915,
        "dpr": 2.625,
        "touch": True,
        "ua": "Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
    },
    {
        "id": "galaxy-s21",
        "name": "Galaxy S21",
        "os": "Android 13",
        "width": 360,
        "height": 800,
        "dpr": 3,
        "touch": True,
        "ua": "Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
    },
    {
        "id": "ipad-mini",
        "name": "iPad mini",
        "os": "iPadOS 17.4",
        "width": 768,
        "height": 1024,
        "dpr": 2,
        "touch": True,
        "ua": "Mozilla/5.0 (iPad; CPU OS 17_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Mobile/15E148 Safari/604.1",
    },
]

NETWORK_PROFILES = [
    {"name": "2G edge", "latency_ms": 400, "download_kbps": 80, "upload_kbps": 40},
    {"name": "3G fast", "latency_ms": 150, "download_kbps": 1600, "upload_kbps": 750},
    {"name": "4G LTE", "latency_ms": 50, "download_kbps": 9000, "upload_kbps": 3000},
    {"name": "Wi-Fi", "latency_ms": 20, "download_kbps": 20000, "upload_kbps": 10000},
    {"name": "offline", "latency_ms": 0, "download_kbps": 0, "upload_kbps": 0},
]

LOCALES = ["en-US", "ru-RU", "de-DE", "fr-FR"]


def make_phones(count: int = 12) -> list[str]:
    return [f"+79{random.randint(100000000, 999999999)}" for _ in range(count)]


def make_postal_codes(count: int = 8) -> list[str]:
    return [f"{random.randint(100000, 999999)}" for _ in range(count)]


def build_dataset() -> dict:
    random.seed(42)
    profiles = []
    for item in BASE_PROFILES:
        profile = dict(item)
        profile["viewport"] = {"width": item["width"], "height": item["height"]}
        profile["landscape"] = {"width": item["height"], "height": item["width"]}
        profile["min_touch_target_px"] = 44
        profiles.append(profile)

    return {
        "seed": 42,
        "generated_at": "2026-11-30",
        "profiles": profiles,
        "networks": NETWORK_PROFILES,
        "locales": LOCALES,
        "phones": make_phones(),
        "postal_codes": make_postal_codes(),
    }


def main() -> None:
    ARTIFACTS.mkdir(exist_ok=True)
    dataset = build_dataset()
    (ARTIFACTS / "mobile-test-data.json").write_text(
        json.dumps(dataset, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"профилей устройств: {len(dataset['profiles'])}")
    print(f"сетевых профилей: {len(dataset['networks'])}")
    print(f"локалей: {len(dataset['locales'])}")
    print(
        f"телефонов: {len(dataset['phones'])}, индексов: {len(dataset['postal_codes'])}"
    )


if __name__ == "__main__":
    main()

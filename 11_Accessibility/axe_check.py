"""Небольшой accessibility-аудит через axe-core в Playwright.

Скрипт открывает страницы демо-приложения, внедряет axe-core с CDN и
сохраняет реальные нарушения WCAG 2.1 A/AA в artifacts/axe-results.json.

Запуск:
    python axe_check.py
"""

import json
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

AXE_URL = "https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.2/axe.min.js"
BASE_URL = os.getenv("SAUCE_BASE_URL", "https://www.saucedemo.com")
SAUCE_USER = os.getenv("SAUCE_STANDARD_USER", "standard_user")
SAUCE_PASSWORD = os.getenv("SAUCE_PASSWORD", "secret_sauce")
ARTIFACTS = Path(__file__).parent / "artifacts"


def scan(page, label: str) -> dict:
    page.add_script_tag(url=AXE_URL)
    result = page.evaluate(
        """async () => await axe.run(document, {
            runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21aa'] }
        })"""
    )
    return {
        "page": label,
        "url": page.url,
        "violations": [
            {
                "id": item["id"],
                "impact": item["impact"],
                "help": item["help"],
                "nodes_count": len(item["nodes"]),
                "example_target": item["nodes"][0]["target"] if item["nodes"] else [],
            }
            for item in result.get("violations", [])
        ],
        "passes_count": len(result.get("passes", [])),
        "incomplete_count": len(result.get("incomplete", [])),
    }


def main() -> None:
    ARTIFACTS.mkdir(exist_ok=True)
    results = []

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 900})

        page.goto(BASE_URL)
        results.append(scan(page, "login"))

        page.locator('[data-test="username"]').fill(SAUCE_USER)
        page.locator('[data-test="password"]').fill(SAUCE_PASSWORD)
        page.locator('[data-test="login-button"]').click()
        page.locator(".inventory_item").first.wait_for()
        results.append(scan(page, "inventory"))
        browser.close()

    (ARTIFACTS / "axe-results.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    for report in results:
        print(
            f"{report['page']}: violations={len(report['violations'])}, passes={report['passes_count']}"
        )
        for violation in report["violations"]:
            print(
                f"  [{violation['impact']}] {violation['id']}: {violation['help']} ({violation['nodes_count']} узлов)"
            )


if __name__ == "__main__":
    main()

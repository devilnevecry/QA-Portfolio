"""Съёмка настоящих скриншотов-доказательств.

Все desktop-скриншоты — 1920×1080, mobile — 390×844 (реальный device viewport).
Скрипт не рисует «красивые» картинки: он открывает демо-приложение, выполняет
действия и сохраняет то, что реально произошло. Для BUG-010 поверх скриншота
добавляется тонкая рамка по фактическим координатам элемента из DOM.

Запуск:
    python capture_evidence.py
"""

import json
from datetime import datetime, timezone
from pathlib import Path

from playwright.sync_api import expect, sync_playwright, ViewportSize

BASE = "https://www.saucedemo.com"
ARTIFACTS = Path(__file__).parent / "artifacts"
DESKTOP: ViewportSize = {"width": 1920, "height": 1080}
MOBILE: ViewportSize = {"width": 390, "height": 844}


def login(page) -> None:
    page.goto(BASE)
    page.locator('[data-test="username"]').fill("standard_user")
    page.locator('[data-test="password"]').fill("secret_sauce")
    page.locator('[data-test="login-button"]').click()
    expect(page.locator(".inventory_item").first).to_be_visible()


def shoot(page, name: str) -> None:
    page.screenshot(path=str(ARTIFACTS / name))
    print("saved", name)


def main() -> None:
    ARTIFACTS.mkdir(exist_ok=True)
    manifest = []

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)

        # --- Desktop ---
        context = browser.new_context(viewport=DESKTOP, device_scale_factor=1)
        page = context.new_page()

        page.goto(BASE)
        shoot(page, "01_login_page_1920x1080.png")

        page.locator('[data-test="login-button"]').click()
        expect(page.locator('[data-test="error"]')).to_be_visible()
        page.wait_for_timeout(300)
        shoot(page, "02_login_validation_1920x1080.png")

        login(page)
        shoot(page, "03_catalog_1920x1080.png")

        page.locator(".inventory_item").filter(
            has_text="Sauce Labs Backpack"
        ).get_by_role("button", name="Add to cart").click()
        page.locator(".inventory_item").filter(
            has_text="Sauce Labs Bike Light"
        ).get_by_role("button", name="Add to cart").click()
        expect(page.locator(".shopping_cart_badge")).to_have_text("2")
        page.locator(".shopping_cart_link").click()
        expect(page.locator(".cart_item")).to_have_count(2)
        shoot(page, "04_cart_two_items_1920x1080.png")

        page.locator(".cart_item").filter(has_text="Sauce Labs Backpack").get_by_role(
            "button", name="Remove"
        ).click()
        expect(page.locator(".cart_item")).to_have_count(1)
        page.locator('[data-test="checkout"]').click()
        page.locator('[data-test="firstName"]').fill("Ivan")
        page.locator('[data-test="lastName"]').fill("Petrov")
        page.locator('[data-test="postalCode"]').fill("101000")
        page.locator('[data-test="continue"]').click()
        expect(page.locator(".summary_total_label")).to_be_visible()
        shoot(page, "05_checkout_after_remove_1920x1080.png")

        page.locator('[data-test="finish"]').click()
        expect(page.locator(".complete-header")).to_be_visible()
        shoot(page, "06_order_complete_1920x1080.png")

        # BUG-006: реально принимаем буквы в postal code
        login(page)
        page.locator(".inventory_item").first.get_by_role(
            "button", name="Add to cart"
        ).click()
        page.locator(".shopping_cart_link").click()
        page.locator('[data-test="checkout"]').click()
        page.locator('[data-test="firstName"]').fill("Ivan")
        page.locator('[data-test="lastName"]').fill("Petrov")
        page.locator('[data-test="postalCode"]').fill("abc")
        page.locator('[data-test="continue"]').click()
        expect(page.locator(".summary_total_label")).to_be_visible()
        shoot(page, "07_bug006_alpha_postal_code_1920x1080.png")

        context.close()

        # --- Mobile 390×844 ---
        mobile = browser.new_context(
            viewport=MOBILE,
            device_scale_factor=3,
            is_mobile=True,
            has_touch=True,
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Mobile/15E148 Safari/604.1",
        )
        phone = mobile.new_page()
        login(phone)
        shoot(phone, "08_mobile_catalog_390x844.png")

        coords = phone.evaluate(
            """() => {
                const r = document.querySelector('#react-burger-menu-btn').getBoundingClientRect();
                return { x: r.x, y: r.y, w: r.width, h: r.height };
            }"""
        )
        measured_w, measured_h = int(coords["w"]), int(coords["h"])
        phone.add_style_tag(
            content=f"""
            .qa-annot {{
                position: fixed;
                left: {coords['x'] - 4}px;
                top: {coords['y'] - 4}px;
                width: {coords['w'] + 8}px;
                height: {coords['h'] + 8}px;
                border: 2px solid #e53935;
                box-shadow: 0 0 0 2px rgba(229,57,53,.25);
                pointer-events: none;
                z-index: 99999;
            }}
            .qa-annot::after {{
                content: '{measured_w}×{measured_h} px';
                position: absolute;
                left: 0;
                top: 28px;
                white-space: nowrap;
                font: 600 12px/1.4 sans-serif;
                color: #fff;
                background: #e53935;
                padding: 2px 5px;
                border-radius: 3px;
            }}
            """
        )
        phone.evaluate("""() => {
            const el = document.createElement('div');
            el.className = 'qa-annot';
            document.body.appendChild(el);
        }""")
        shoot(phone, "09_bug010_touch_target_390x844.png")
        manifest.append(
            {"screenshot": "09_bug010_touch_target_390x844.png", "measured": coords}
        )
        mobile.close()
        browser.close()

    (ARTIFACTS / "capture-manifest.json").write_text(
        json.dumps(
            {
                "captured_at": datetime.now(timezone.utc).isoformat(),
                "desktop_viewport": DESKTOP,
                "mobile_viewport": MOBILE,
                "source": BASE,
                "annotations": manifest,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()

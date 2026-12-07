"""Мобильные тесты на Playwright device emulation.

Проверяют адаптивность, тач-взаимодействие, отсутствие горизонтального скролла,
смену ориентации и известный дефект размера тач-цели.
"""

import pytest
from playwright.sync_api import expect

from conftest import DATA

MIN_TOUCH = 44


def _no_horizontal_scroll(page) -> bool:
    return page.evaluate(
        "() => document.documentElement.scrollWidth <= window.innerWidth"
    )


@pytest.mark.mobile
def test_no_horizontal_scroll(mobile_page):
    page, profile = mobile_page
    assert _no_horizontal_scroll(page), f"Горизонтальный скролл на {profile['name']}"


@pytest.mark.mobile
def test_add_to_cart_by_tap(mobile_page):
    page, _ = mobile_page
    page.locator(".inventory_item").first.get_by_role(
        "button", name="Add to cart"
    ).tap()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")


@pytest.mark.mobile
def test_product_name_and_button_do_not_overlap(mobile_page):
    """Проверка, по которой BUG-007 был закрыт как Not a Bug."""
    page, _ = mobile_page
    boxes = page.evaluate(
        """() => {
            const item = document.querySelector('.inventory_item');
            const name = item.querySelector('.inventory_item_name').getBoundingClientRect();
            const btn = item.querySelector('button').getBoundingClientRect();
            return {
                vertical: Math.min(name.bottom, btn.bottom) - Math.max(name.top, btn.top),
                horizontal: Math.min(name.right, btn.right) - Math.max(name.left, btn.left)
            };
        }"""
    )
    assert boxes["vertical"] <= 0, f"Кнопка перекрывает название по вертикали: {boxes}"


@pytest.mark.mobile
@pytest.mark.known_bug
@pytest.mark.xfail(
    strict=True, reason="BUG-010: кнопка 'Add to cart' имеет высоту 34 px"
)
def test_add_to_cart_touch_target_is_large_enough(mobile_page):
    page, _ = mobile_page
    size = page.evaluate(
        """() => {
            const btn = document.querySelector('.inventory_item button');
            const r = btn.getBoundingClientRect();
            return { w: Math.round(r.width), h: Math.round(r.height) };
        }"""
    )
    assert size["h"] >= MIN_TOUCH, f"Высота тач-цели {size['h']}px < {MIN_TOUCH}px"


@pytest.mark.mobile
@pytest.mark.known_bug
@pytest.mark.xfail(
    strict=True, reason="BUG-010: кнопка 'Open Menu' имеет размер 20x20 px"
)
def test_menu_button_touch_target(mobile_page):
    page, _ = mobile_page
    size = page.evaluate(
        """() => {
            const btn = document.querySelector('#react-burger-menu-btn');
            const r = btn.getBoundingClientRect();
            return { w: Math.round(r.width), h: Math.round(r.height) };
        }"""
    )
    assert (
        size["w"] >= MIN_TOUCH and size["h"] >= MIN_TOUCH
    ), f"Кнопка меню слишком мала: {size}"


@pytest.mark.mobile
@pytest.mark.known_bug
@pytest.mark.xfail(
    strict=True, reason="BUG-010: пункты бокового меню имеют высоту 41 px"
)
def test_sidebar_links_touch_target(mobile_page):
    page, _ = mobile_page
    page.locator("#react-burger-menu-btn").tap()
    heights = page.evaluate(
        """() => [...document.querySelectorAll('.bm-item')]
            .map(el => Math.round(el.getBoundingClientRect().height))
            .filter(h => h > 0)"""
    )
    assert all(
        height >= MIN_TOUCH for height in heights
    ), f"Высота пунктов меню: {heights}"


@pytest.mark.mobile
def test_orientation_change(mobile_page):
    page, profile = mobile_page
    landscape = profile["landscape"]
    page.set_viewport_size(landscape)
    assert _no_horizontal_scroll(
        page
    ), f"Горизонтальный скролл в landscape на {profile['name']}"


@pytest.mark.mobile
def test_checkout_flow_on_mobile(mobile_page):
    page, _ = mobile_page
    page.locator(".inventory_item").first.get_by_role(
        "button", name="Add to cart"
    ).tap()
    page.locator(".shopping_cart_link").tap()
    page.locator('[data-test="checkout"]').tap()
    page.locator('[data-test="firstName"]').fill("Ivan")
    page.locator('[data-test="lastName"]').fill("Petrov")
    page.locator('[data-test="postalCode"]').fill(DATA["postal_codes"][0])
    page.locator('[data-test="continue"]').tap()
    page.locator('[data-test="finish"]').tap()
    expect(page.locator(".complete-header")).to_have_text("Thank you for your order!")

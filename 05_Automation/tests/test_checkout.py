"""Тесты оформления заказа."""

import pytest
from playwright.sync_api import expect

from config import BASE_URL
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage


def _prepare_checkout(page, product: str = "Sauce Labs Backpack") -> CheckoutPage:
    """Добавляет товар и открывает первый шаг оформления."""
    InventoryPage(page).add_to_cart(product)
    CartPage(page).open().start_checkout()
    return CheckoutPage(page)


@pytest.mark.smoke
def test_checkout_happy_path(logged_in_page):
    """Полный путь оформления заказа."""
    checkout = _prepare_checkout(logged_in_page)
    checkout.fill_info("Ivan", "Petrov", "101000")
    expect(logged_in_page.locator(".title")).to_have_text("Checkout: Overview")

    checkout.finish()
    expect(checkout.complete_header).to_have_text("Thank you for your order!")
    expect(logged_in_page).to_have_url(f"{BASE_URL}/checkout-complete.html")


@pytest.mark.negative
@pytest.mark.parametrize(
    "first,last,postal,expected_error",
    [
        ("", "Petrov", "101000", CheckoutPage.ERROR_FIRST_NAME),
        ("Ivan", "", "101000", CheckoutPage.ERROR_LAST_NAME),
        ("Ivan", "Petrov", "", CheckoutPage.ERROR_POSTAL_CODE),
    ],
    ids=["empty-first-name", "empty-last-name", "empty-postal-code"],
)
def test_checkout_required_fields(logged_in_page, first, last, postal, expected_error):
    """Проверка обязательных полей формы."""
    checkout = _prepare_checkout(logged_in_page)
    checkout.fill_info(first, last, postal)
    checkout.should_show_error(expected_error)


@pytest.mark.calculation
def test_total_calculation(logged_in_page):
    """Проверка расчёта: товар $29.99 + налог 8% = $32.39."""
    checkout = _prepare_checkout(logged_in_page)
    checkout.fill_info("Ivan", "Petrov", "101000")

    assert checkout.money(checkout.item_total_label) == pytest.approx(29.99)
    assert checkout.money(checkout.tax_label) == pytest.approx(2.40)
    assert checkout.money(checkout.total_label) == pytest.approx(32.39)


@pytest.mark.regression
def test_cancel_returns_to_cart(logged_in_page):
    """Отмена оформления возвращает в корзину без потери товаров."""
    checkout = _prepare_checkout(logged_in_page)
    checkout.cancel_button.click()
    expect(logged_in_page.locator(".title")).to_have_text("Your Cart")

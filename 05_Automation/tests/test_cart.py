"""Тесты корзины."""

from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage


def test_cart_holds_added_items(logged_in_page):
    """Все добавленные товары появляются в корзине."""
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Bike Light")

    cart = CartPage(logged_in_page).open()
    cart.expect_items_count(2)
    assert set(cart.names_list()) == {
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
    }


def test_remove_item_from_cart(logged_in_page):
    """Удаление позиции из корзины."""
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Bike Light")

    cart = CartPage(logged_in_page).open().remove_item("Sauce Labs Backpack")
    cart.expect_items_count(1)
    assert cart.names_list() == ["Sauce Labs Bike Light"]


def test_empty_cart(logged_in_page):
    """Пустая корзина не содержит позиций."""
    cart = CartPage(logged_in_page).open()
    cart.expect_items_count(0)


def test_continue_shopping_returns_to_catalog(logged_in_page):
    """Кнопка Continue Shopping возвращает в каталог."""
    cart = CartPage(logged_in_page).open()
    cart.continue_shopping_button.click()
    expect(logged_in_page.locator(".title")).to_have_text("Products")

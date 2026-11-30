"""Page Object: страница корзины."""

from playwright.sync_api import Page, expect

from config import BASE_URL


class CartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.title = page.locator(".title")
        self.items = page.locator(".cart_item")
        self.names = page.locator(".cart_item .inventory_item_name")
        self.checkout_button = page.locator('[data-test="checkout"]')
        self.continue_shopping_button = page.locator('[data-test="continue-shopping"]')

    def open(self) -> "CartPage":
        self.page.goto(f"{BASE_URL}/cart.html")
        return self

    def remove_item(self, name: str) -> "CartPage":
        self.items.filter(has_text=name).get_by_role("button", name="Remove").click()
        return self

    def start_checkout(self) -> "CartPage":
        self.checkout_button.click()
        return self

    def names_list(self) -> list[str]:
        return self.names.all_inner_texts()

    def expect_items_count(self, count: int) -> None:
        expect(self.items).to_have_count(count)

"""Page Object: каталог товаров."""

from playwright.sync_api import Page, expect

from config import BASE_URL


class InventoryPage:
    SORT_NAME_ASC = "az"
    SORT_NAME_DESC = "za"
    SORT_PRICE_ASC = "lohi"
    SORT_PRICE_DESC = "hilo"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.title = page.locator(".title")
        self.items = page.locator(".inventory_item")
        self.names = page.locator(".inventory_item_name")
        self.prices = page.locator(".inventory_item_price")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")
        self.sort_dropdown = page.locator("select.product_sort_container")
        self.menu_button = page.locator("#react-burger-menu-btn")
        self.logout_link = page.locator("#logout_sidebar_link")
        self.reset_link = page.locator("#reset_sidebar_link")

    def open(self) -> "InventoryPage":
        self.page.goto(f"{BASE_URL}/inventory.html")
        return self

    def item(self, name: str):
        """Локатор карточки товара по названию."""
        return self.items.filter(
            has=self.page.locator(".inventory_item_name", has_text=name)
        )

    def add_to_cart(self, name: str) -> "InventoryPage":
        self.item(name).get_by_role("button", name="Add to cart").click()
        return self

    def remove_from_cart(self, name: str) -> "InventoryPage":
        self.item(name).get_by_role("button", name="Remove").click()
        return self

    def sort_by(self, value: str) -> "InventoryPage":
        self.sort_dropdown.select_option(value)
        return self

    def open_product(self, name: str) -> "InventoryPage":
        self.names.filter(has_text=name).first.click()
        # Клик инициирует SPA-навигацию — ждём смены URL, иначе assertions
        # выполняются ещё на странице каталога (нестабильность в первом прогоне).
        self.page.wait_for_url("**/inventory-item.html?id=*")
        return self

    def names_list(self) -> list[str]:
        return self.names.all_inner_texts()

    def prices_as_floats(self) -> list[float]:
        return [
            float(price.replace("$", "")) for price in self.prices.all_inner_texts()
        ]

    def expect_cart_count(self, count: int) -> None:
        if count == 0:
            expect(self.cart_badge).to_have_count(0)
        else:
            expect(self.cart_badge).to_have_text(str(count))

    def logout(self) -> None:
        self.menu_button.click()
        self.logout_link.click()

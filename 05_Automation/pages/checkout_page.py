"""Page Object: оформление заказа (шаги 1 и 2 + подтверждение)."""

from playwright.sync_api import Locator, Page, expect

from config import BASE_URL


class CheckoutPage:
    ERROR_FIRST_NAME = "First Name is required"
    ERROR_LAST_NAME = "Last Name is required"
    ERROR_POSTAL_CODE = "Postal Code is required"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.first_name_input = page.locator('[data-test="firstName"]')
        self.last_name_input = page.locator('[data-test="lastName"]')
        self.postal_code_input = page.locator('[data-test="postalCode"]')
        self.continue_button = page.locator('[data-test="continue"]')
        self.finish_button = page.locator('[data-test="finish"]')
        self.cancel_button = page.locator('[data-test="cancel"]')
        self.error_message = page.locator('[data-test="error"]')
        self.item_total_label = page.locator(".summary_subtotal_label")
        self.tax_label = page.locator(".summary_tax_label")
        self.total_label = page.locator(".summary_total_label")
        self.complete_header = page.locator(".complete-header")

    def open(self) -> "CheckoutPage":
        self.page.goto(f"{BASE_URL}/checkout-step-one.html")
        return self

    def fill_info(self, first: str, last: str, postal: str) -> "CheckoutPage":
        self.first_name_input.fill(first)
        self.last_name_input.fill(last)
        self.postal_code_input.fill(postal)
        self.continue_button.click()
        return self

    def finish(self) -> "CheckoutPage":
        self.finish_button.click()
        return self

    def should_show_error(self, text: str) -> None:
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_contain_text(text)

    @staticmethod
    def money(locator: Locator) -> float:
        """Достаёт число из текста вида 'Item total: $29.99'."""
        return float(locator.inner_text().split("$")[-1].replace(",", ""))

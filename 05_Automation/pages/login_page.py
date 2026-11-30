"""Page Object: страница авторизации."""

from playwright.sync_api import Page, expect

from config import BASE_URL


class LoginPage:
    ERROR_USERNAME_REQUIRED = "Username is required"
    ERROR_PASSWORD_REQUIRED = "Password is required"
    ERROR_INVALID_CREDENTIALS = "Username and password do not match"
    ERROR_LOCKED_OUT = "this user has been locked out"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.username_input = page.locator('[data-test="username"]')
        self.password_input = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        self.error_message = page.locator('[data-test="error"]')

    def open(self) -> "LoginPage":
        self.page.goto(BASE_URL)
        return self

    def login(self, username: str, password: str) -> "LoginPage":
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        return self

    def should_show_error(self, text: str) -> None:
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_contain_text(text)

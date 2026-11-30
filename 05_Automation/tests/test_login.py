"""Тесты формы авторизации."""

import pytest
from playwright.sync_api import expect

from config import BASE_URL, LOCKED_USER, PASSWORD, STANDARD_USER
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_login_with_valid_credentials(page):
    """Позитивный сценарий: валидные данные → каталог."""
    LoginPage(page).open().login(STANDARD_USER, PASSWORD)
    expect(page).to_have_url(f"{BASE_URL}/inventory.html")


@pytest.mark.negative
def test_login_with_invalid_password(page):
    """Негативный сценарий: неверный пароль."""
    login = LoginPage(page)
    login.open().login(STANDARD_USER, "wrong_password")
    login.should_show_error(LoginPage.ERROR_INVALID_CREDENTIALS)
    expect(page).to_have_url(BASE_URL + "/")


@pytest.mark.negative
def test_login_locked_out_user(page):
    """Негативный сценарий: заблокированный пользователь."""
    login = LoginPage(page)
    login.open().login(LOCKED_USER, PASSWORD)
    login.should_show_error(LoginPage.ERROR_LOCKED_OUT)


@pytest.mark.negative
def test_login_with_empty_fields(page):
    """Негативный сценарий: пустые поля."""
    login = LoginPage(page)
    login.open()
    login.login_button.click()
    login.should_show_error(LoginPage.ERROR_USERNAME_REQUIRED)


@pytest.mark.negative
@pytest.mark.parametrize(
    "username,password,expected_error",
    [
        ("", PASSWORD, LoginPage.ERROR_USERNAME_REQUIRED),
        (STANDARD_USER, "", LoginPage.ERROR_PASSWORD_REQUIRED),
        ("unknown_user", PASSWORD, LoginPage.ERROR_INVALID_CREDENTIALS),
        (STANDARD_USER, PASSWORD.upper(), LoginPage.ERROR_INVALID_CREDENTIALS),
    ],
    ids=["empty-username", "empty-password", "unknown-user", "case-sensitive-password"],
)
def test_login_validation_matrix(page, username, password, expected_error):
    """Матрица валидации на основе таблицы принятия решений."""
    login = LoginPage(page)
    login.open().login(username, password)
    login.should_show_error(expected_error)


@pytest.mark.smoke
def test_logout(page):
    """Проверка завершения сессии."""
    from pages.inventory_page import InventoryPage

    LoginPage(page).open().login(STANDARD_USER, PASSWORD)
    inventory = InventoryPage(page)
    inventory.logout()
    expect(page).to_have_url(BASE_URL + "/")

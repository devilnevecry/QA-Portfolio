"""Фикстуры Playwright для всех тестов."""

import pytest
from playwright.sync_api import sync_playwright

from config import PASSWORD, STANDARD_USER, VIEWPORT
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def browser():
    """Один браузер на всю сессию тестов (быстрее, чем на каждый тест)."""
    with sync_playwright() as playwright:
        instance = playwright.chromium.launch(headless=True)
        yield instance
        instance.close()


@pytest.fixture
def page(browser):
    """Свежий контекст (изолированная сессия) для каждого теста."""
    context = browser.new_context(viewport=VIEWPORT)
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture
def login_page(page):
    """Страница логина."""
    return LoginPage(page)


@pytest.fixture
def logged_in_page(page):
    """Страница, на которой уже выполнен вход под standard_user."""
    LoginPage(page).open().login(STANDARD_USER, PASSWORD)
    return page

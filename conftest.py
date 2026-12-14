import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage


@pytest.fixture
def login_page(page: Page):
    login = LoginPage(page)
    login.navigate()
    return login
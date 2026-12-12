import pytest
from playwright.sync_api import Page
from pages.shop_pages import LoginPage


@pytest.fixture
def login_page(page: Page):
    lp = LoginPage(page)
    lp.open()
    return lp


@pytest.fixture
def auth_page(page: Page):
    lp = LoginPage(page)
    lp.open()
    lp.login("standard_user", "secret_sauce")
    return page

from playwright.sync_api import Playwright


@pytest.fixture
def api_request_context(playwright: Playwright):
    request_context = playwright.request.new_context()
    yield request_context
    request_context.dispose()

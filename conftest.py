import pytest
import allure
from playwright.sync_api import Page, Playwright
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


@pytest.fixture
def api_request_context(playwright: Playwright):
    request_context = playwright.request.new_context()
    yield request_context
    request_context.dispose()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("page")
        if page:
            allure.attach(
                page.screenshot(),
                name="failure_screenshot",
                attachment_type=allure.attachment_type.PNG,
            )

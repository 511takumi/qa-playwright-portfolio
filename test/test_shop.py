import pytest
import allure
from playwright.sync_api import Page, expect
from pages.shop_pages import LoginPage, InventoryPage, CartPage, CheckoutPage


@allure.feature("UI: Оформление заказа")
@allure.title("Полный сквозной сценарий покупки товара (E2E)")
def test_full_order_flow(auth_page: Page):

    inventory = InventoryPage(auth_page)
    inventory.add_backpack()
    inventory.go_to_cart()

    cart = CartPage(auth_page)
    cart.proceed_to_checkout()

    checkout = CheckoutPage(auth_page)
    checkout.fill_info_and_finish("Takumi", "Fujiwara", "629730")
    expect(checkout.complete_header).to_have_text("Thank you for your order!")


@allure.feature("UI: Авторизация")
@allure.title("Проверка ошибок входа: {username}")
@pytest.mark.parametrize("username, password, error_text", [
    ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),
    ("standard_user", "wrong_pass", "Username and password do not match"),
    ("", "", "Username is required"),
    ("standard_user", "", "Password is required"),
])
def test_login_errors(page: Page, login_page: LoginPage, username: str, password: str, error_text: str):
    login_page.login(username, password)
    expect(page.locator("[data-test='error']")).to_contain_text(error_text)


@allure.feature("UI: Авторизация")
@allure.title("Сохранение состояния сессии (Storage State)")
def test_save_auth_state(page: Page, login_page: LoginPage):
    login_page.login("standard_user", "secret_sauce")
    page.context.storage_state(path="state.json")


@allure.feature("UI: Каталог и корзина")
@allure.title("Быстрое добавление товара в корзину с готовой сессией")
def test_fast_add_to_cart_with_state(auth_page: Page):
    inventory = InventoryPage(auth_page)
    inventory.add_backpack()
    inventory.go_to_cart()
    expect(auth_page.locator(".shopping_cart_badge")).to_have_text("1")

@allure.feature("UI: Каталог и корзина")
@allure.title("Добавление двух товаров в корзину (рюкзак и велофонарь)")
def test_add_two_items_to_cart(auth_page: Page):
    inventory = InventoryPage(auth_page)
    inventory.add_backpack()
    inventory.add_bike_light()
    inventory.go_to_cart()
    expect(auth_page.locator(".shopping_cart_badge")).to_have_text("2")

@allure.feature("UI: Каталог и корзина")
@allure.title("Сортировка товаров по возрастанию цены (Low to High)")
def test_sort_by_price_low_to_high(auth_page: Page):
    inventory = InventoryPage(auth_page)
    inventory.sort_by_price_low_to_high()
    prices = inventory.get_all_prices()
    assert prices == sorted(prices), f"Цены не отсортированы по возрастанию: {prices}"





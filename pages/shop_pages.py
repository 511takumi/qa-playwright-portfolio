from playwright.sync_api import Page


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_btn = page.locator("#login-button")

    def open(self):
        self.page.goto("https://saucedemo.com")

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_btn.click()


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.add_backpack_btn = page.locator("#add-to-cart-sauce-labs-backpack")
        self.add_bike_light_btn = page.locator("#add-to-cart-sauce-labs-bike-light")
        self.cart_link = page.locator(".shopping_cart_link")
        self.sort_select = page.locator(".product_sort_container")
        self.item_prices = page.locator(".inventory_item_price")

    def add_backpack(self):
        self.add_backpack_btn.click()

    def add_bike_light(self):
        self.add_bike_light_btn.click()

    def go_to_cart(self):
        self.cart_link.click()

    def sort_by_price_low_to_high(self):
        self.sort_select.select_option("lohi")

    def get_all_prices(self) -> list[float]:
        raw_prices = self.item_prices.all_inner_texts()
        return [float(price.replace("$", "")) for price in raw_prices]


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.checkout_btn = page.locator("#checkout")

    def proceed_to_checkout(self):
        self.checkout_btn.click()


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")
        self.continue_btn = page.locator("#continue")
        self.finish_btn = page.locator("#finish")
        self.complete_header = page.locator(".complete-header")

    def fill_info_and_finish(self, first: str, last: str, zip_code: str):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(zip_code)
        self.continue_btn.click()
        self.finish_btn.click()

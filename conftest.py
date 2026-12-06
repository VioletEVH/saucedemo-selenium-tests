import os

import pytest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages import LoginPage, ShoppingPage, InventoryPage, CheckoutPage


@pytest.fixture
def driver():
    options = Options()
    if os.environ.get("HEADLESS") == "1":
        options.add_argument("--headless=new")
    d = webdriver.Chrome(options=options)
    yield d
    d.quit()


@pytest.fixture
def login_in_driver(driver):
    page = LoginPage(driver)
    page.standard_login()
    return driver


@pytest.fixture
def checkout_driver(login_in_driver, driver):
    # 跳转购物清单
    inventory = InventoryPage(login_in_driver)
    inventory.cart_to_list()

    # 跳转结算页
    inventory.refresh_checkout()

    return driver


@pytest.fixture
def ultimate_checkout_driver(checkout_driver, driver):
    # 输入数据
    checkout = CheckoutPage(checkout_driver)
    checkout.input_info_account("join", "bob", "123")

    # 继续跳转
    checkout.continue_checkout()

    return driver


@pytest.fixture
def checkout_driver_with_product(login_in_driver, driver):
    # 添加商品
    inventory = InventoryPage(login_in_driver)
    inventory.add_cart("backpack")

    # 跳转购物清单
    inventory.cart_to_list()

    # 跳转结算页
    inventory.refresh_checkout()

    return driver


@pytest.fixture
def ultimate_checkout_driver_with_product(checkout_driver_with_product, driver):
    # 输入数据
    checkout = CheckoutPage(checkout_driver_with_product)
    checkout.input_info_account("join", "bob", "123")

    # 继续跳转
    checkout.continue_checkout()

    return driver

import pytest
from selenium.webdriver.common.by import By

from pages import MenuPage


# 测试汉堡菜单
# 测试 1：打开外层菜单
def test_open_outside_menu(login_in_driver):
    # 登录准备
    menu = MenuPage(login_in_driver)

    # 打开菜单
    assert menu.is_open_outside_menu()


# 测试 2：一级菜单跳转
@pytest.mark.parametrize(
    "locator,expected_url",
    [
        ("inventory_sidebar_link", "inventory.html"),
        ("about_sidebar_link", "saucelabs.com"),
        ("logout_sidebar_link", "saucedemo.com"),
    ],
)
def test_menu_primary_link(login_in_driver, locator, expected_url):
    # 登录准备
    menu = MenuPage(login_in_driver)

    # 打开菜单
    menu.is_open_outside_menu()

    # 跳转
    menu.refresh_link(locator)

    # 断言测试
    assert expected_url in menu.driver.current_url


# 测试 3：打开二级菜单
def test_open_secondary_menu(login_in_driver):
    # 登录准备
    menu = MenuPage(login_in_driver)

    # 打开一级菜单
    isOpened = menu.is_open_outside_menu()

    # 打开二级菜单
    if isOpened:
        menu.is_open_inside_menu()

    assert menu.driver.find_element(By.ID, "dynamic_catalog_submenu")


# 测试 3：二级菜单跳转
@pytest.mark.parametrize(
    "locator,expected_url",
    [
        ("dynamic_catalog_lazy_load_link", "dynamic-catalog-lazy-load.html"),
        ("dynamic_catalog_spinner_link", "dynamic-catalog-spinner.html"),
        ("dynamic_catalog_slider_link", "dynamic-catalog-slider.html"),
    ],
)
def test_menu_secondary_link(login_in_driver, locator, expected_url):
    # 登录准备
    menu = MenuPage(login_in_driver)

    # 打开外层菜单
    isOpened = menu.is_open_outside_menu()

    # 打开内层菜单
    if isOpened:
        menu.is_open_inside_menu()

    # 跳转
    menu.refresh_link(locator)

    # 断言测试
    assert expected_url in menu.driver.current_url


# 测试 4：清空购物车后，购物车图标状态
def test_reset_after_cart(login_in_driver):
    # 登录准备
    menu = MenuPage(login_in_driver)

    # 添加商品
    menu.add_cart("backpack")

    # 打开外层菜单
    isOpened = menu.is_open_outside_menu()

    # 打开内层菜单
    if isOpened:
        menu.is_open_inside_menu()

    # 清空
    menu.reset()

    # 断言测试：购物车图标数字不存在
    assert menu.cart_count() == 0

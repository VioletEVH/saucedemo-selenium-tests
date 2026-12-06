import pytest
from selenium.webdriver.common.by import By

from pages import CheckoutPage, InventoryPage


# 测试 1：跳转结算页面
def test_refresh_checkout(checkout_driver):
    checkout = CheckoutPage(checkout_driver)

    # 断言测试
    assert "checkout-step-one.html" in checkout.driver.current_url


# 测试 2：取消结算
def test_cancel_checkout(checkout_driver):
    checkout = CheckoutPage(checkout_driver)

    # 取消结算
    checkout.refresh_inventory_list()

    # 断言测试：清单页面url：cart.html
    assert "cart.html" in checkout.driver.current_url


# 测试 3：账户数据填写错误
@pytest.mark.parametrize(
    "first_name,last_name,postal_code,expected_error",
    [
        ("", "bob", "123", "First Name is required"),
        ("join", "", "123", "Last Name is required"),
        ("join", "bob", "", "Postal Code is required"),
    ],
)
def test_write_account(
    checkout_driver, first_name, last_name, postal_code, expected_error
):
    checkout = CheckoutPage(checkout_driver)

    # 输入数据
    checkout.input_info_account(first_name, last_name, postal_code)

    # 预期错误进行
    checkout.continue_checkout_error()

    # 断言测试
    assert (
        expected_error
        in checkout.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text
    )


# 测试 4：正常进入，结算时没有商品,测试商品列表没有商品
def test_checkout_no_product(checkout_driver):
    checkout = CheckoutPage(checkout_driver)

    # 输入数据
    checkout.input_info_account("join", "bob", "123")

    # 继续跳转
    checkout.continue_checkout()

    # 断言测试
    assert "checkout-step-two.html" in checkout.driver.current_url
    assert (
        len(
            checkout.driver.find_elements(
                By.CSS_SELECTOR, "[data-test='inventory-item']"
            )
        )
        == 0
    )


# 测试 5：结算时有商品，测试是否存在商品
def test_checkout_have_product(ultimate_checkout_driver_with_product):
    checkout = CheckoutPage(ultimate_checkout_driver_with_product)

    # 断言测试
    assert (
        len(
            checkout.driver.find_elements(
                By.CSS_SELECTOR, "[data-test='inventory-item']"
            )
        )
        == 1
    )


# 测试 6：添加后删除，结算时无商品
def test_checkout_add_remove_no_product(login_in_driver):
    # 登录
    inventory = InventoryPage(login_in_driver)

    # 添加商品
    inventory.add_cart("backpack")

    # 删除商品
    inventory.remove_cart("backpack")

    # 跳转购物清单
    inventory.cart_to_list()

    # 跳转结算页
    inventory.refresh_checkout()

    # 输入数据
    checkout = CheckoutPage(login_in_driver)
    checkout.input_info_account("join", "bob", "123")

    # 继续跳转
    checkout.continue_checkout()

    # 断言测试
    assert (
        len(
            checkout.driver.find_elements(
                By.CSS_SELECTOR, "[data-test='inventory-item']"
            )
        )
        == 0
    )


# 测试 7：添加后删除，结算时有商品
def test_checkout_add_remove_have_product(login_in_driver):
    # 登录
    inventory = InventoryPage(login_in_driver)

    # 添加商品
    inventory.add_cart("backpack")
    inventory.add_cart("bike-light")

    # 删除商品
    inventory.remove_cart("backpack")

    # 跳转购物清单
    inventory.cart_to_list()

    # 跳转结算页
    inventory.refresh_checkout()

    # 输入数据
    checkout = CheckoutPage(login_in_driver)
    checkout.input_info_account("join", "bob", "123")

    # 继续跳转
    checkout.continue_checkout()

    # 断言测试
    assert (
        len(
            checkout.driver.find_elements(
                By.CSS_SELECTOR, "[data-test='inventory-item']"
            )
        )
        == 1
    )


# 测试 9：取消结算
def test_ultimate_cancel_checkout(ultimate_checkout_driver):
    checkout = CheckoutPage(ultimate_checkout_driver)

    # 取消结算
    checkout.cancel_step()

    # 断言测试：页面url跳转
    assert "inventory.html" in checkout.driver.current_url


# 测试 10：完成结算
def test_ultimate_finish_checkout(ultimate_checkout_driver):
    checkout = CheckoutPage(ultimate_checkout_driver)

    # 取消结算
    checkout.finish_step()

    # 断言测试：页面url跳转
    assert "checkout-complete.html" in checkout.driver.current_url


# 测试 11：完成结算后返回
def test_back_shopping(ultimate_checkout_driver):
    checkout = CheckoutPage(ultimate_checkout_driver)
    # 完成结算
    checkout.finish_step()

    # 返回
    checkout.back_shopping()

    assert "inventory.html" in checkout.driver.current_url

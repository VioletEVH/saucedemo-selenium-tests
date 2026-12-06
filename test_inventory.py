from selenium.webdriver.common.by import By

from pages import InventoryPage, ShoppingPage


# 测试：跳转到购物清单
def test_inventory_list(login_in_driver):

    # 跳转购物清单
    inventory = InventoryPage(login_in_driver)
    inventory.cart_to_list()

    # 断言测试：清单页面url：cart.html
    assert "cart.html" in inventory.driver.current_url


# 测试：添加商品后，跳转购物清单查看清单内容
def test_add_inventory_list(login_in_driver):

    # 添加商品
    shopping = ShoppingPage(login_in_driver)
    shopping.add_cart("backpack")

    # 跳转购物清单
    inventory = InventoryPage(login_in_driver)
    inventory.cart_to_list()

    # 断言测试：cart.html
    assert "cart.html" in inventory.driver.current_url

    # 断言测试：清单页商品数量
    assert (
        len(
            inventory.driver.find_elements(
                By.CSS_SELECTOR, "[data-test='inventory-item']"
            )
        )
        == 1
    )


# 测试：购物清单页删除商品后的状态
def test_remove_inventory_list(login_in_driver):

    # 添加商品
    shopping = ShoppingPage(login_in_driver)
    shopping.add_cart("backpack")

    # 跳转购物清单
    inventory = InventoryPage(login_in_driver)
    inventory.cart_to_list()

    # 删除商品
    inventory.remove_cart("backpack")

    # 断言测试：cart.html
    assert "cart.html" in inventory.driver.current_url

    # 断言测试：清单页商品数量
    assert (
        len(
            inventory.driver.find_elements(
                By.CSS_SELECTOR, "[data-test='inventory-item']"
            )
        )
        == 0
    )

from pages import ShoppingPage


# 测试 1：添加商品
def test_add_cart_from_shopping(login_in_driver):
    # 添加商品
    shopping = ShoppingPage(login_in_driver)
    shopping.add_cart("backpack")

    # 测试断言：购物车数字
    assert shopping.cart_count() == 1


# 测试 2：删除商品
def test_remove_cart_from_shopping(login_in_driver):
    # 删除商品
    shopping = ShoppingPage(login_in_driver)
    shopping.add_cart("backpack")
    shopping.add_cart("bike-light")
    shopping.remove_cart("backpack")

    # 测试断言：购物车数字
    assert shopping.cart_count() == 1


# 测试 3：az排序
def test_az_sort(login_in_driver):
    # 登录
    shopping = ShoppingPage(login_in_driver)

    # 选择 value 排序
    shopping.sort("az")

    # 测试比较
    names = shopping.all_product_names()
    assert names == sorted(names)


# 测试 4：za排序
def test_za_sort(login_in_driver):
    # 登录
    shopping = ShoppingPage(login_in_driver)

    # 选择 value 排序
    shopping.sort("za")

    names = shopping.all_product_names()
    assert names == sorted(names, reverse=True)


# 测试 5：lohi排序
def test_lohi_sort(login_in_driver):
    # 登录
    shopping = ShoppingPage(login_in_driver)

    # 选择 value 排序
    shopping.sort("lohi")

    prices = shopping.all_product_prices()
    assert prices == sorted(prices)


# 测试 6：hilo排序
def test_hilo_sort(login_in_driver):
    # 登录
    shopping = ShoppingPage(login_in_driver)

    # 选择 value 排序
    shopping.sort("hilo")

    prices = shopping.all_product_prices()
    assert prices == sorted(prices, reverse=True)

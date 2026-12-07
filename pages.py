from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


# 基类
class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def wait(self, locator, timeout=20):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    # 显示：购物车商品数量
    def cart_count(self):
        badges = self.driver.find_elements(
            By.CSS_SELECTOR, "[data-test='shopping-cart-badge']"
        )
        if not badges:
            return 0
        return int(badges[0].text)

    # 点击：商品页-添加商品
    def add_cart(self, product_id):
        self.driver.find_element(By.ID, f"add-to-cart-sauce-labs-{product_id}").click()

    # 点击：商品页/购物车清单页-删除商品
    def remove_cart(self, product_id):
        self.driver.find_element(By.ID, f"remove-sauce-labs-{product_id}").click()

    # 点击：购物车图标-跳转购物车清单
    def cart_to_list(self):
        self.driver.find_element(
            By.CSS_SELECTOR, "[data-test='shopping-cart-link']"
        ).click()
        self.wait((By.CSS_SELECTOR, "[data-test='cart-list']"))


# 登录
class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    def open(self):
        self.driver.get(self.URL)

    def login(self, username, password):
        self.driver.find_element(By.ID, "user-name").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()

        self.wait((By.CLASS_NAME, "inventory_item"))

    def standard_login(self):
        self.open()
        self.login("standard_user", "secret_sauce")


# 汉堡菜单
class MenuPage(BasePage):
    # 点击：打开最外层菜单
    def is_open_outside_menu(self):
        self.driver.find_element(By.ID, "react-burger-menu-btn").click()
        # 等待动画结束，一直存在的link能够进行真正交互
        WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable((By.ID, "inventory_sidebar_link"))
        )
        # 同时检查元素已经显示
        menu = self.driver.find_element(By.CLASS_NAME, "bm-menu-wrap")
        return menu.get_attribute("aria-hidden") == "false"

    # 点击：打开内层二级菜单
    def is_open_inside_menu(self):
        self.driver.find_element(By.ID, "dynamic_catalog_sidebar_link").click()
        submenu_link = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable((By.ID, "dynamic_catalog_lazy_load_link"))
        )
        return submenu_link.is_displayed()

    # 点击：跳转页面
    def refresh_link(self, locator):
        self.driver.find_element(By.ID, locator).click()

    # 点击：清空购物内容
    def reset(self):
        self.driver.find_element(By.ID, "reset_sidebar_link").click()


# 商品页
class ShoppingPage(BasePage):
    # 点击：select选择排序方式
    def sort(self, value):
        select = Select(
            self.driver.find_element(
                By.CSS_SELECTOR, "[data-test='product-sort-container']"
            )
        )
        select.select_by_value(value)

    # 收集商品名字
    def all_product_names(self):
        items = self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")
        return [name.text for name in items]

    # 收集商品价格
    def all_product_prices(self):
        items = self.driver.find_elements(By.CLASS_NAME, "inventory_item_price")
        return [float(price.text.replace("$", "")) for price in items]


# 购物清单
class InventoryPage(BasePage):
    # 显示：购物车清单商品
    def list_count(self):
        count = self.driver.find_elements(
            By.CSS_SELECTOR, "[data-test='inventory-item']"
        )
        if not count:
            return 0
        return len(count)

    # 点击：购物车清单页-返回商品页
    def refresh_shopping(self):
        self.driver.find_element(By.ID, "continue-shopping").click()
        self.wait((By.CLASS_NAME, "inventory_item"))

    # 点击：跳转结算页
    def refresh_checkout(self):
        self.driver.find_element(By.ID, "checkout").click()
        self.wait((By.ID, "continue"))


# 结算
class CheckoutPage(BasePage):
    # 点击：返回购物清单
    def refresh_inventory_list(self):
        self.driver.find_element(By.ID, "cancel").click()
        self.wait((By.CSS_SELECTOR, "[data-test='cart-list']"))

    # 点击：继续结算(账户数据格式错误)
    def continue_checkout_error(self):
        self.driver.find_element(By.ID, "continue").click()
        self.wait((By.CSS_SELECTOR, "[data-test='error']"))

    # 点击：继续结算，正常进行
    def continue_checkout(self):
        self.driver.find_element(By.ID, "continue").click()
        self.wait((By.ID, "finish"))

    # 输入：三项账户数据
    def input_info_account(self, first_name, last_name, postal_code):
        self.driver.find_element(By.ID, "first-name").send_keys(first_name)
        self.driver.find_element(By.ID, "last-name").send_keys(last_name)
        self.driver.find_element(By.ID, "postal-code").send_keys(postal_code)

    # 点击：取消结算，返回商品页
    def cancel_step(self):
        self.driver.find_element(By.ID, "cancel").click()
        self.wait((By.CLASS_NAME, "inventory_item"))

    # 点击：完成结算
    def finish_step(self):
        self.driver.find_element(By.ID, "finish").click()
        self.wait((By.ID, "back-to-products"))

    # 点击：完成结算后返回商品页
    def back_shopping(self):
        self.driver.find_element(By.ID, "back-to-products").click()
        self.wait((By.CLASS_NAME, "inventory_item"))

# 测试：登录
def test_login(login_in_driver):
    # 测试断言：inventory.html
    assert "inventory.html" in login_in_driver.current_url

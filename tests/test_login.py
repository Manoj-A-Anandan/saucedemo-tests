import pytest
from pages.login_page import LoginPage

def test_valid_login(driver):
    lp = LoginPage(driver)
    lp.login("standard_user", "secret_sauce")
    assert "inventory" in driver.current_url

@pytest.mark.parametrize("username,password", [
    ("locked_out_user", "secret_sauce"),
    ("problem_user", "wrong_pass"),
    ("", "secret_sauce"),
    ("standard_user", "")
])
def test_invalid_login(driver, username, password):
    lp = LoginPage(driver)
    lp.login(username, password)
    assert "Epic sadface" in lp.get_error()

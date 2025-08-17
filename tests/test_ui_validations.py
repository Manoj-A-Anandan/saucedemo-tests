from pages.login_page import LoginPage

def test_logo_display(driver):
    logo = driver.find_element("class name", "login_logo")
    assert logo.is_displayed()

def test_placeholder_texts(driver):
    username = driver.find_element("id", "user-name").get_attribute("placeholder")
    password = driver.find_element("id", "password").get_attribute("placeholder")
    assert username == "Username"
    assert password == "Password"

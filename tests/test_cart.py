from pages.login_page import LoginPage
from selenium.webdriver.common.by import By

def test_add_remove_cart(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    assert driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text == "1"

    driver.find_element(By.ID, "remove-sauce-labs-backpack").click()
    cart = driver.find_element(By.CLASS_NAME, "shopping_cart_link").text
    assert cart == ""

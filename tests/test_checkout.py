from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from selenium.webdriver.common.by import By

def test_checkout_flow(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    InventoryPage(driver).open_cart()
    CartPage(driver).proceed_to_checkout()

    co = CheckoutPage(driver)
    co.fill_info("John", "Doe", "12345")
    co.finish_order()
    assert "THANK YOU" in co.get_confirmation().upper()

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_inventory_display(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    assert len(inv.get_items()) > 0

def test_sorting_options(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    options = inv.get_sorting_options()
    assert "Price (low to high)" in options

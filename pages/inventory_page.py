from selenium.webdriver.common.by import By

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.items = (By.CLASS_NAME, "inventory_item")
        self.sort_dropdown = (By.CLASS_NAME, "product_sort_container")
        self.cart_icon = (By.CLASS_NAME, "shopping_cart_link")

    def get_items(self):
        return self.driver.find_elements(*self.items)

    def open_cart(self):
        self.driver.find_element(*self.cart_icon).click()

    def get_sorting_options(self):
        dropdown = self.driver.find_element(*self.sort_dropdown)
        return [opt.text for opt in dropdown.find_elements(By.TAG_NAME, "option")]

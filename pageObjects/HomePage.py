import time
from pageObjects.CheckoutPage import CheckoutPage
from selenium.webdriver.common.by import By


class HomePage:

    def __init__(self, driver):
        self.driver = driver
    shop = (By.LINK_TEXT, "Shop")
    image = (By.LINK_TEXT, "Blackberry")
    success = (By.CSS_SELECTOR, "[class*='btn-success']")
    dependent_button = (By.XPATH, "parent::h4/parent::div/parent::div/div[2]/button")
    primary_checkout = (By.CSS_SELECTOR, "a[class*='btn-primary']")
    sec_checkout = (By.CSS_SELECTOR, "[class*='btn-success']")

    def homepage(self):
        return self.driver.find_element(*HomePage.shop)

    def select_item(self):
        return self.driver.find_element(*HomePage.image).find_element(*HomePage.dependent_button)

    def primary_check(self):
        return self.driver.find_element(*HomePage.primary_checkout)

    def sec_check(self):
        self.driver.find_element(*HomePage.sec_checkout).click()
        time.sleep(5)
        checkoutpage = CheckoutPage(self.driver)
        return checkoutpage






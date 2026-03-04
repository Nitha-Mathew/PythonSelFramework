from selenium.webdriver.common.by import By
from pageObjects.ConfirmPage import ConfirmPage


class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver

    country = (By.CSS_SELECTOR, "input[id='country']")
    drop_box = (By.LINK_TEXT, "India")
    agree_box = (By.CSS_SELECTOR, "label[for='checkbox2']")
    purchase = (By.CSS_SELECTOR, "input[class*='btn-success']")

    def enter_country(self):
        return self.driver.find_element(*CheckoutPage.country)

    def drop_down(self):
        return self.driver.find_element(*CheckoutPage.drop_box)

    def checkbox(self):
        return self.driver.find_element(*CheckoutPage.agree_box)

    def purchase_click(self):
        self.driver.find_element(*CheckoutPage.purchase).click()
        confirmpage = ConfirmPage(self.driver)
        return confirmpage
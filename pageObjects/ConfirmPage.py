from selenium.webdriver.common.by import By


class ConfirmPage:

    def __init__(self, driver):
        self.driver = driver

    alert = (By.CSS_SELECTOR, "div[class*='alert-success']")

    def alert_msg(self):
        return self.driver.find_element(*ConfirmPage.alert).text


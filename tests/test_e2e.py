import time
from pageObjects.HomePage import HomePage
from pageObjects.CheckoutPage import CheckoutPage
import pytest
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By

@pytest.mark.usefixtures("setup")
class TestOne:
    def test_e2e(self, setup):
        homepage = HomePage(self.driver)
        homepage.homepage().click()
        homepage.select_item().click()
        time.sleep(2)
        self.driver.execute_script("window.scrollBy(0,-250)")
        homepage.primary_check().click()
        time.sleep(5)
        checkoutPage = homepage.sec_check()
        checkoutPage.enter_country().send_keys("India")
        wait = WebDriverWait(self.driver, 5)
        wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT, "India")))
        checkoutPage.drop_down().click()
        checkoutPage.checkbox().click()
        confirmpage = checkoutPage.purchase_click()
        msg = confirmpage.alert_msg()
        assert "Success! Thank you!" in msg
        self.driver.get_screenshot_as_file("screen.png")











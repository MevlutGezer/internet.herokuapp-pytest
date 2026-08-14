from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AlertsPage(BasePage):
    PATH = "/javascript_alerts"

    JS_ALERT_BUTTON = (By.XPATH, "//button[text()='Click for JS Alert']")
    RESULT_TEXT = (By.ID, "result")

    def __init__(self, driver):
        super().__init__(driver)

    def open(self, base_url):
        self.driver.get(base_url + self.PATH)

    def click_js_alert_button(self):
        self.click_element(self.JS_ALERT_BUTTON)

    def accept_javascript_alert(self):
        alert = self.driver.switch_to.alert
        alert.accept()

    def get_result_text(self):
        return self.get_element_text(self.RESULT_TEXT)
   
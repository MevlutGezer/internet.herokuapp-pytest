from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckboxesPage(BasePage):
    URL = "https://the-internet.herokuapp.com/checkboxes"

    CHECKBOX_1 = (By.CSS_SELECTOR, "form#checkboxes input:nth-of-type(1)")
    CHECKBOX_2 = (By.CSS_SELECTOR, "form#checkboxes input:nth-of-type(2)")

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        self.driver.get(self.URL)

    def toggle_checkbox_1(self):
        self.click_element(self.CHECKBOX_1)

    def is_checkbox_1_selected(self):
        return self.driver.find_element(*self.CHECKBOX_1).is_selected()

    def is_checkbox_2_selected(self):
        return self.driver.find_element(*self.CHECKBOX_2).is_selected()



from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage

class DropdownPage(BasePage):
    URL = "https://the-internet.herokuapp.com/dropdown"
    DROPDOWN_ELEMENT = (By.ID, "dropdown")

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        self.driver.get(self.URL)    

    def select_option_by_text(self, text):
        dropdown_html = self.driver.find_element(*self.DROPDOWN_ELEMENT)
        select_object = Select(dropdown_html)
        select_object.select_by_visible_text(text)

    def get_selected_option_text(self):
        dropdown_html = self.driver.find_element(*self.DROPDOWN_ELEMENT)
        select_object = Select(dropdown_html)
        return select_object.first_selected_option.text    
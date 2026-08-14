from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AddRemovePage(BasePage):
    URL = "https://the-internet.herokuapp.com/add_remove_elements/"

    ADD_ELEMENT_BUTTON = (By.XPATH, "//button[text()='Add Element']")
    DELETE_BUTTON = (By.XPATH, "//button[text()='Delete']")

    def __init__(self, driver):
        super().__init__(driver)

    def open(self):
        self.driver.get(self.URL)

    def click_add_element(self):
        self.click_element(self.ADD_ELEMENT_BUTTON)

    def is_delete_button_displayed(self):
        try:
            return self.driver.find_element(*self.DELETE_BUTTON).is_displayed()
        except:
            return False

               

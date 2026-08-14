from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    PATH = "/login"

    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH_MESSAGE = (By.ID, "flash")

    def __init__(self, driver):
        super().__init__(driver)

    def open(self, base_url):
        self.driver.get(base_url + self.PATH)

    def login(self, username, password):
        self.send_keys_to_element(self.USERNAME_INPUT, username)
        self.send_keys_to_element(self.PASSWORD_INPUT, password)
        self.click_element(self.LOGIN_BUTTON)

    def get_flash_message_text(self):
        return self.get_element_text(self.FLASH_MESSAGE)

            


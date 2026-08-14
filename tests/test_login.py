from pages.login_page import LoginPage

def test_successful_login(driver, config):
    login_page = LoginPage(driver)
    login_page.open(config["base_url"])
    
    login_page.login("tomsmith", "SuperSecretPassword!")

    actual_message = login_page.get_flash_message_text()
    assert "You logged into a secure area!" in actual_message

def test_invalid_login(driver, config):
    login_page = LoginPage(driver)
    login_page.open(config["base_url"])
    
    login_page.login("yanlis_kullanici", "YanlisSifre123!")
    
    actual_message = login_page.get_flash_message_text()
    assert "username is invalid" in actual_message.lower()

import pytest
import json
import os
from selenium import webdriver

@pytest.fixture(scope="session")
def config():
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config", "config.json")
    with open(config_path, "r") as config_file:
        data = json.load(config_file)
    return data

@pytest.fixture
def driver(config):
    browser_name = config.get("browser", "chrome").lower()
    if browser_name == "chrome":
        driver = webdriver.Chrome()
    elif browser_name == "firefox":
        driver = webdriver.Firefox()
    elif browser_name == "edge":
        driver = webdriver.Edge()  
    else:
        raise Exception(f"Unsupported browser type: {browser_name}") 
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()        


        
    
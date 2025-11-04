import pytest
import os
from selenium import webdriver
from dotenv import load_dotenv

load_dotenv()

@pytest.fixture(scope = "session")

def browser():
    browser_name=os.getenv("BROWSER","firefox")
    if browser_name=="firefox":
        driver=webdriver.Firefox()

    elif browser_name=="chrome":
        driver=webdriver.Chrome()

    else:
        raise Exception(f"Browser {browser_name} is not supported")

    driver.maximize_window()

    yield driver

    driver.quit()



import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from pages.login_page import LoginPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from appium.webdriver.common.appiumby import AppiumBy
import os
@pytest.fixture(scope="class")
def driver():
    # Use local phone ID if running locally, use 'emulator-5554' if running on GitHub
    device_name = os.getenv("DEVICE_NAME", "863d00583048303634510cfb40274c")
    
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = device_name

@pytest.fixture(scope="class")
def driver():
    # Use local phone ID if running locally, use 'emulator-5554' if running on GitHub
    device_name = os.getenv("DEVICE_NAME", "863d00583048303634510cfb40274c")
    
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = device_name
    # ... rest of your code ...
@pytest.fixture(scope="class")
def driver():
    print("\n--- Starting Appium Session (Only ONCE for all tests) ---")
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "863d00583048303634510cfb40274c"
    options.app_package = "com.saang.vansale"
    options.app_activity = "com.saang.vansale.MainActivity"
    options.automation_name = "UiAutomator2"
    options.no_reset = False 
    options.ignore_hidden_api_policy_error = True 

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    
    # Log in automatically
    login_page = LoginPage(driver)
    login_page.enter_username("u2")
    login_page.enter_password("Test@123")
    login_page.select_company("Rastilari")
    login_page.click_login()
    
    # WAIT FOR DASHBOARD TO LOAD
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((AppiumBy.XPATH, "//*[contains(@content-desc, 'Customers') and @clickable='true']"))
    )
    
    yield driver 
    
    print("\n--- Closing Appium Session ---")
    try:
        driver.quit()
    except:
        pass
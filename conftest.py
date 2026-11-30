import pytest
import os
from appium import webdriver
from appium.options.android import UiAutomator2Options
from pages.login_page import LoginPage

@pytest.fixture(scope="class")
def driver():
    # Use local phone ID if running locally, use 'emulator-5554' if running on GitHub
    device_name = os.getenv("DEVICE_NAME", "863d00583048303634510cfb40274c")
    
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = device_name
    
    # Point to the APK file (relative path)
    apk_path = os.path.abspath("./apk/vansale.apk")
    options.app = apk_path 
    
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
    
    yield driver 
    
    print("\n--- Closing Appium Session ---")
    try:
        driver.quit()
    except:
        pass
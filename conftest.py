import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from pages.login_page import LoginPage

# THE FIX: Changed scope from "function" to "class"
@pytest.fixture(scope="class")
def driver():
    print("\n--- Starting Appium Session (Only ONCE for all tests in the class) ---")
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
    
    yield driver # Passes the driver to the tests
    
    print("\n--- Closing Appium Session (After ALL tests are done) ---")
    try:
        driver.quit()
    except:
        pass
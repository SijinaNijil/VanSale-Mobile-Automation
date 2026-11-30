from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class DashboardPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        
        # Using a robust XPath to find the Customers button
        self.CUSTOMERS_BTN = (AppiumBy.XPATH, "//*[contains(@content-desc, 'Customers') and @clickable='true']")

    def open_customers(self):
        print("Opening Customers list...")
        btn = self.wait.until(EC.presence_of_element_located(self.CUSTOMERS_BTN))
        try:
            btn.click()
        except:
            self.driver.execute_script('mobile: clickGesture', {'elementId': btn.id})
            
    def go_back_to_home(self):
        print("Going back to Dashboard...")
        for _ in range(3):
            try:
                # If the Customers button is visible, we are on the Dashboard
                self.driver.find_element(*self.CUSTOMERS_BTN)
                print("✅ Already on Dashboard.")
                break
            except:
                # If not, try to click the 'Back' button
                try:
                    back_btn = self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Back")
                    self.driver.execute_script('mobile: clickGesture', {'elementId': back_btn.id})
                    time.sleep(2)
                except:
                    break
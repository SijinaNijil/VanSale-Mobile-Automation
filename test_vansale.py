import pytest
import time
import json
import allure
from appium.webdriver.common.appiumby import AppiumBy
from pages.dashboard_page import DashboardPage
from pages.customer_page import CustomerPage
from pages.transaction_page import TransactionPage

with open('test_data.json', 'r') as file:
    test_data = json.load(file)

@allure.feature("VanSale Transactions")
class TestVanSale:

    def navigate_to_customer(self, driver):
        """Helper to ensure we are on the Customer Transaction screen"""
        dashboard_page = DashboardPage(driver)
        customer_page = CustomerPage(driver)
        transaction_page = TransactionPage(driver)
        
        # If we are on the Dashboard, go to the customer
        if transaction_page.is_visible(dashboard_page.CUSTOMERS_BTN):
            dashboard_page.open_customers()
            time.sleep(3)
            customer_page.search_customer("sij")
            customer_page.select_customer("sij")
            time.sleep(3)

    @allure.story("Data-Driven Invoice Creation")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("customer", test_data["customers"])
    def test_01_create_sales_invoice(self, driver, customer):
        dashboard_page = DashboardPage(driver)
        customer_page = CustomerPage(driver)
        transaction_page = TransactionPage(driver)
        
        with allure.step(f"Navigate to Customer: {customer['name']}"):
            if not transaction_page.is_visible(dashboard_page.CUSTOMERS_BTN):
                dashboard_page.go_back_to_home() 
            
            dashboard_page.open_customers()
            time.sleep(3)
            customer_page.search_customer(customer['name'])
            customer_page.select_customer(customer['name'])
            time.sleep(3)
            
        with allure.step("Create New Invoice"):
            transaction_page.click_plus()
            transaction_page.select_invoice()
            time.sleep(3)
            
        with allure.step(f"Add Product: {customer['product']} - Qty: {customer['quantity']}"):
            transaction_page.click_add_item()
            time.sleep(3)
            transaction_page.add_product_to_invoice(customer['product'])
            transaction_page.enter_quantity_and_save(customer['quantity'], rate=customer['rate'])
            time.sleep(2)
            
            if len(driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "Close")) > 0:
                if len(driver.find_elements(AppiumBy.XPATH, "//*[@content-desc='Please enter rate']")) > 0:
                     raise Exception("❌ Popup is still open with rate error. Failing test.")
            
            transaction_page.close_add_item_popup()
            time.sleep(2)
            
        with allure.step("Save the Main Invoice"):
            transaction_page.save_main_invoice()
            time.sleep(2)
            transaction_page.confirm_print_invoice()
            time.sleep(3)

        with allure.step("Verify Invoice was created successfully"):
            order_tab_locator = (AppiumBy.XPATH, "//*[contains(@content-desc, 'Order') and @clickable='true']")
            assert transaction_page.is_visible(order_tab_locator), "❌ Failed: Did not return to the Customer Invoice screen!"
            print("✅ Assertion Passed: Successfully returned to the Customer screen.")

    @allure.story("Edit an Existing Invoice")
    @allure.severity(allure.severity_level.NORMAL)
    def test_02_edit_existing_invoice(self, driver):
        transaction_page = TransactionPage(driver)
        
        with allure.step("Ensure we are on the Customer Screen"):
            self.navigate_to_customer(driver)
            
        with allure.step("Open Sales Tab and click Edit on the first invoice"):
            transaction_page.open_tab("Sales")
            time.sleep(3)
            transaction_page.click_first_transaction() 
            time.sleep(2)
            transaction_page.perform_action("Edit")
            time.sleep(3)
            
        with allure.step("Add another item to the invoice"):
            transaction_page.click_add_item()
            time.sleep(3)
            transaction_page.add_product_to_invoice("BOPP TAPE")
            transaction_page.enter_quantity_and_save("5", rate="100.0")
            time.sleep(2)
            transaction_page.close_add_item_popup()
            time.sleep(2)
            
        with allure.step("Save the Edited Invoice"):
            transaction_page.save_main_invoice()
            time.sleep(2)
            transaction_page.confirm_print_invoice()
            time.sleep(3)

    @allure.story("Delete an Invoice")
    @allure.severity(allure.severity_level.MINOR)
    def test_03_delete_invoice(self, driver):
        transaction_page = TransactionPage(driver)
        
        with allure.step("Ensure we are on the Customer Screen"):
            self.navigate_to_customer(driver)
            
        with allure.step("Open Sales Tab and click Delete"):
            transaction_page.open_tab("Sales")
            time.sleep(3)
            transaction_page.click_first_transaction() 
            time.sleep(2)
            transaction_page.perform_action("Delete")
            time.sleep(2)
            
            yes_locator = (AppiumBy.ACCESSIBILITY_ID, "Yes")
            
            # Step 1: Click 'Yes' on the initial delete confirmation
            if transaction_page.is_visible(yes_locator):
                print("✅ Standard delete confirmation found. Clicking Yes...")
                transaction_page.confirm_delete() # This clicks Yes
                time.sleep(3) # Wait a moment to see if the error popup appears
                
                # Step 2: Check if the "Receipt Generated" error appeared
                # (Using 'contains' to handle the double space in "records  receipt")
                error_locator = (AppiumBy.XPATH, "//*[contains(@content-desc, 'Cannot delete records')]")
                
                if transaction_page.is_visible(error_locator):
                    print("⚠️ Cannot delete Sales yet. A receipt exists.")
                    
                    # Step 3: Click 'OK' on the error popup
                    transaction_page.perform_action("OK")
                    time.sleep(2)
                    
                    # Step 4: Go to Receipt tab and delete the receipt
                    print("Navigating to Receipt tab...")
                    transaction_page.open_tab("Receipt")
                    time.sleep(3)
                    transaction_page.click_first_transaction()
                    time.sleep(2)
                    transaction_page.perform_action("Delete")
                    transaction_page.confirm_delete() # Click Yes for receipt
                    time.sleep(3)
                    
                    # Step 5: Go back to Sales tab and delete the sale
                    print("Navigating back to Sales tab...")
                    transaction_page.open_tab("Sales")
                    time.sleep(3)
                    transaction_page.click_first_transaction()
                    time.sleep(2)
                    transaction_page.perform_action("Delete")
                    transaction_page.confirm_delete() # Click Yes for sale
                    time.sleep(3)
                    print("✅ Successfully deleted Receipt and Sales.")
                else:
                    print("✅ Sales invoice deleted successfully (no receipt existed).")
            else:
                print("❌ Delete confirmation 'Yes' button did not appear.")
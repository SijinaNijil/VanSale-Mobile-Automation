import pytest
import time
import allure
from pages.dashboard_page import DashboardPage
from pages.customer_page import CustomerPage
from pages.transaction_page import TransactionPage

@allure.feature("VanSale Transactions")
class TestVanSale:

    @allure.story("Complete Invoice Lifecycle")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_01_create_sales_invoice(self, driver):
        """Step 1: Select Customer, Add Item, and Save Invoice"""
        dashboard_page = DashboardPage(driver)
        customer_page = CustomerPage(driver)
        transaction_page = TransactionPage(driver)
        
        with allure.step("Navigate to Customers and select 'sij'"):
            dashboard_page.open_customers()
            time.sleep(3)
            customer_page.search_customer("sij")
            customer_page.select_customer("sij")
            time.sleep(3)
            
        with allure.step("Create New Invoice"):
            transaction_page.click_plus()
            transaction_page.select_invoice()
            time.sleep(3)
            
        with allure.step("Add Product and Set Quantity"):
            transaction_page.click_add_item()
            time.sleep(3)
            transaction_page.add_product_to_invoice("LARI SWEET KERNEL")
            transaction_page.enter_quantity_and_save("10", rate="150.0")
            time.sleep(2)
            transaction_page.close_add_item_popup()
            time.sleep(2)
            
        with allure.step("Save the Main Invoice"):
            transaction_page.save_main_invoice()
            time.sleep(2)
            transaction_page.confirm_print_invoice()
            time.sleep(3)
            # After this step, the app is back on the Customer Transaction screen

    @allure.story("Complete Invoice Lifecycle")
    @allure.severity(allure.severity_level.NORMAL)
    def test_02_edit_existing_invoice(self, driver):
        """Step 2: Open Sales Tab, Edit an Invoice, and Save (No customer search needed)"""
        transaction_page = TransactionPage(driver)
        
        with allure.step("Open Sales Tab and click Edit on the first invoice"):
            transaction_page.open_tab("Sales")
            time.sleep(3)
            
            # Click the first transaction in the list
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

    @allure.story("Complete Invoice Lifecycle")
    @allure.severity(allure.severity_level.MINOR)
    def test_03_delete_invoice(self, driver):
        """Step 3: Open Sales Tab, Delete an Invoice, and Confirm (No customer search needed)"""
        transaction_page = TransactionPage(driver)
        
        with allure.step("Open Sales Tab and click Delete"):
            transaction_page.open_tab("Sales")
            time.sleep(3)
            
            # Click the first transaction in the list
            transaction_page.click_first_transaction() 
            time.sleep(2)
            transaction_page.perform_action("Delete")
            time.sleep(2)
            transaction_page.confirm_delete()
            time.sleep(3)
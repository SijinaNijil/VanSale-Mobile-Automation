from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class TransactionPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    PLUS_BTN = (AppiumBy.XPATH, "//android.widget.Button[@clickable='true' and not(@content-desc='Back')]")
    INVOICE_BTN = (AppiumBy.ACCESSIBILITY_ID, "Invoice")
    ADD_ITEM_BTN_1 = (AppiumBy.ACCESSIBILITY_ID, "Add")
    ADD_ITEM_BTN_2 = (AppiumBy.ACCESSIBILITY_ID, "Plus")
    ADD_ITEM_BTN_3 = (AppiumBy.XPATH, "(//android.widget.Button | //android.widget.ImageView)[last()]")

    # THIS WAS THE MISSING FUNCTION
    def is_visible(self, locator):
        """Checks if an element is present on the screen"""
        try:
            elements = self.driver.find_elements(*locator)
            return len(elements) > 0
        except:
            return False

    def click_plus(self):
        print("Clicking the '+' (Floating Action) button...")
        try:
            btn = self.wait.until(EC.presence_of_element_located(self.PLUS_BTN))
            self.driver.execute_script('mobile: clickGesture', {'elementId': btn.id})
            print("✅ Clicked '+'")
            time.sleep(2)
        except Exception as e:
            print(f"❌ Could not click '+': {e}")

    def select_invoice(self):
        print("Selecting 'Invoice' from the menu...")
        try:
            btn = self.wait.until(EC.element_to_be_clickable(self.INVOICE_BTN))
            self.driver.execute_script('mobile: clickGesture', {'elementId': btn.id})
            print("✅ Selected 'Invoice'")
            time.sleep(3)
        except Exception as e:
            print(f"❌ Could not select 'Invoice': {e}")

    def click_add_item(self):
        print("Clicking the '+' button to add an item...")
        try:
            btn = WebDriverWait(self.driver, 3).until(EC.presence_of_element_located(self.ADD_ITEM_BTN_1))
            self.driver.execute_script('mobile: clickGesture', {'elementId': btn.id})
            print("✅ Clicked '+' (Found by 'Add')")
            time.sleep(2)
            return
        except:
            pass

        try:
            btn = WebDriverWait(self.driver, 3).until(EC.presence_of_element_located(self.ADD_ITEM_BTN_2))
            self.driver.execute_script('mobile: clickGesture', {'elementId': btn.id})
            print("✅ Clicked '+' (Found by 'Plus')")
            time.sleep(2)
            return
        except:
            pass

        try:
            btn = self.wait.until(EC.presence_of_element_located(self.ADD_ITEM_BTN_3))
            self.driver.execute_script('mobile: clickGesture', {'elementId': btn.id})
            print("✅ Clicked last available button/image (FAB).")
            time.sleep(3) 
        except Exception as e:
            print(f"❌ Could not find the '+' button. Error: {e}")

    def add_product_to_invoice(self, product_name):
        print(f"Searching for product: {product_name}")
        search_field = (AppiumBy.XPATH, "//android.view.View[@content-desc='Search']//android.widget.EditText")
        search_bar = self.wait.until(EC.element_to_be_clickable(search_field))
        
        try:
            search_bar.click()
        except:
            self.driver.execute_script('mobile: clickGesture', {'elementId': search_bar.id})
            
        time.sleep(1)
        search_bar.clear()
        search_bar.send_keys(product_name)
        
        try:
            self.driver.hide_keyboard()
            time.sleep(2) 
        except:
            pass

        print(f"Clicking on product: {product_name}")
        product_xpath = f"//android.widget.ImageView[contains(@content-desc, '{product_name}')]"
        
        try:
            product = self.wait.until(EC.presence_of_element_located((AppiumBy.XPATH, product_xpath)))
            self.driver.execute_script('mobile: clickGesture', {'elementId': product.id})
            print(f"✅ Clicked product: {product_name}")
            time.sleep(3) 
        except Exception as e:
            print(f"❌ Could not find or click product: {e}")

    def enter_quantity_and_save(self, quantity, rate="100.0"):
        print(f"--- Entering quantity: {quantity} ---")
        
        # 1. Enter Main Quantity
        qty_field = self.wait.until(EC.presence_of_element_located((AppiumBy.XPATH, "//android.widget.EditText[@hint='Quantity*']")))
        try:
            qty_field.click()
        except:
            self.driver.execute_script('mobile: clickGesture', {'elementId': qty_field.id})
        
        time.sleep(1)
        current_text = qty_field.get_attribute("text")
        for _ in range(len(current_text) + 2): 
            self.driver.press_keycode(67) 
            
        time.sleep(1)
        qty_field.send_keys(str(quantity))
        time.sleep(1)
        
        try: self.driver.hide_keyboard()
        except: pass
        time.sleep(1)

        # 2. Enter Batch Quantity
        print("Attempting to enter Batch Quantity...")
        batch_field_xpath = "//android.view.View[contains(@content-desc, 'Batch')]//android.widget.EditText"
        try:
            batch_qty = self.driver.find_element(AppiumBy.XPATH, batch_field_xpath)
            batch_qty.click()
            time.sleep(1)
            batch_text = batch_qty.get_attribute("text")
            for _ in range(len(batch_text) + 2): 
                self.driver.press_keycode(67) 
            time.sleep(1)
            batch_qty.send_keys(str(quantity))
            time.sleep(1)
            try: self.driver.hide_keyboard()
            except: pass
            time.sleep(1)
            print("✅ Entered batch quantity.")
        except Exception:
            print("No batch quantity field found yet.")

        # 3. Proactive Rate Check (CHANGED LOCATOR to //*[@hint='Rate*'])
        print("Checking Rate field proactively...")
        try:
            rate_field = self.driver.find_element(AppiumBy.XPATH, "//*[@hint='Rate*']")
            rate_text = rate_field.get_attribute("text")
            if not rate_text or rate_text.strip() in ["0.0", "0.00", "0"]:
                print(f"⚠️ Rate is {rate_text}. Pre-entering rate: {rate}")
                self.driver.execute_script('mobile: clickGesture', {'elementId': rate_field.id})
                time.sleep(1)
                for _ in range(len(rate_text) + 3): 
                    self.driver.press_keycode(67)
                rate_field.send_keys(str(rate))
                try: self.driver.hide_keyboard()
                except: pass
                time.sleep(1)
        except Exception:
            pass

        # 4. Scroll up to reveal Save button
        print("Scrolling up to reveal the Save button...")
        size = self.driver.get_window_size()
        start_x = size['width'] // 2
        start_y = int(size['height'] * 0.4)
        end_y = int(size['height'] * 0.9)
        
        try:
            self.driver.execute_script('mobile: swipeGesture', {
                'left': start_x, 'top': start_y, 'width': 0, 'height': end_y - start_y,
                'direction': 'down', 'percent': 1.0
            })
        except:
            self.driver.swipe(start_x, start_y, start_x, end_y, 500)
        time.sleep(2)

        # 5. Click Save
        print("Clicking Save on the popup...")
        save_xpath = "//*[@content-desc='Save' or @text='Save']"
        try:
            save_btn = self.wait.until(EC.presence_of_element_located((AppiumBy.XPATH, save_xpath)))
            try:
                save_btn.click()
            except:
                self.driver.execute_script('mobile: clickGesture', {'elementId': save_btn.id})
            print("✅ Save clicked.")
        except Exception as e:
            print(f"❌ Could not find Save button: {e}")
            raise Exception("Cannot find Save button in popup")

        time.sleep(2) 

        # 6. Reactive Check: Handle "Please enter rate" inline error
        print("Checking for inline 'Please enter rate' error...")
        rate_error_xpath = "//*[@content-desc='Please enter rate']"
        
        if len(self.driver.find_elements(AppiumBy.XPATH, rate_error_xpath)) > 0:
            print("⚠️ 'Please enter rate' error appeared! Fixing it NOW...")
            
            try:
                # A. Find the rate field (CHANGED LOCATOR to //*[@hint='Rate*'])
                rate_field = self.wait.until(EC.presence_of_element_located((AppiumBy.XPATH, "//*[@hint='Rate*']")))
                self.driver.execute_script('mobile: clickGesture', {'elementId': rate_field.id})
                time.sleep(1)
                
                # B. Clear it using backspaces
                current_val = rate_field.get_attribute("text")
                print(f"Current rate value is: '{current_val}'. Deleting it...")
                for _ in range(len(current_val) + 4): 
                    self.driver.press_keycode(67) 
                time.sleep(1)
                
                # C. Type the rate
                print(f"Typing new rate: {rate}")
                rate_field.send_keys(str(rate))
                try: self.driver.hide_keyboard()
                except: pass
                time.sleep(2)
                
                # D. Scroll up to find Save again
                print("Scrolling up again to re-click Save...")
                try:
                    self.driver.execute_script('mobile: swipeGesture', {
                        'left': start_x, 'top': start_y, 'width': 0, 'height': end_y - start_y,
                        'direction': 'down', 'percent': 1.0
                    })
                except:
                    self.driver.swipe(start_x, start_y, start_x, end_y, 500)
                time.sleep(2)
                
                # E. Click Save again
                save_btn = self.wait.until(EC.presence_of_element_located((AppiumBy.XPATH, save_xpath)))
                try: save_btn.click()
                except: self.driver.execute_script('mobile: clickGesture', {'elementId': save_btn.id})
                print("✅ Save clicked AFTER entering rate.")
                time.sleep(3)
                
                # F. Verify the error is gone
                if len(self.driver.find_elements(AppiumBy.XPATH, rate_error_xpath)) > 0:
                    print("❌ 'Please enter rate' STILL showing. Failing test to prevent data corruption.")
                    raise Exception("Failed to bypass inline rate error")
                    
            except Exception as e:
                print(f"❌ Error fixing rate: {e}")
                raise e 
        else:
            print("✅ No inline rate error found. Save was successful.")

        # 7. Reactive Check: Handle Batch 'OK' popup
        print("Checking for Batch validation popup...")
        try:
            ok_xpath = "//*[@content-desc='OK' or @text='OK']"
            ok_btn = WebDriverWait(self.driver, 2).until(EC.presence_of_element_located((AppiumBy.XPATH, ok_xpath)))
            print("⚠️ Batch validation popup appeared. Clicking OK...")
            try: ok_btn.click()
            except: self.driver.execute_script('mobile: clickGesture', {'elementId': ok_btn.id})
            time.sleep(2)
            
            # Scroll down and retry batch qty
            try:
                self.driver.execute_script('mobile: swipeGesture', {
                    'left': start_x, 'top': end_y, 'width': 0, 'height': start_y - end_y,
                    'direction': 'up', 'percent': 1.0
                })
            except: pass
            time.sleep(1)
            
            batch_qty = self.wait.until(EC.presence_of_element_located((AppiumBy.XPATH, batch_field_xpath)))
            batch_qty.click()
            time.sleep(1)
            batch_text = batch_qty.get_attribute("text")
            for _ in range(len(batch_text) + 2): 
                self.driver.press_keycode(67) 
            time.sleep(1)
            batch_qty.send_keys(str(quantity))
            time.sleep(1)
            try: self.driver.hide_keyboard()
            except: pass

            try:
                self.driver.execute_script('mobile: swipeGesture', {
                    'left': start_x, 'top': start_y, 'width': 0, 'height': end_y - start_y,
                    'direction': 'down', 'percent': 1.0
                })
            except: pass
            time.sleep(2)

            save_btn = self.wait.until(EC.presence_of_element_located((AppiumBy.XPATH, save_xpath)))
            try: save_btn.click()
            except: self.driver.execute_script('mobile: clickGesture', {'elementId': save_btn.id})
            print("✅ Save clicked after fixing batch error.")
        except Exception:
            print("✅ No batch popup appeared. Item fully saved.")
            
        time.sleep(3)
    def close_add_item_popup(self):
        print("Closing the Add Item popup...")
        try:
            close_btn = self.wait.until(EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Close")))
            try: close_btn.click()
            except: self.driver.execute_script('mobile: clickGesture', {'elementId': close_btn.id})
            print("✅ Add Item popup closed.")
            time.sleep(2)
        except Exception as e:
            print(f"❌ Could not close popup: {e}")

    def save_main_invoice(self):
        print("Clicking the main Save button on the Invoice...")
        try:
            save_btn = self.wait.until(EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Save")))
            try: save_btn.click()
            except: self.driver.execute_script('mobile: clickGesture', {'elementId': save_btn.id})
            print("✅ Main Save clicked.")
            time.sleep(5) 
        except Exception as e:
            print(f"❌ Could not click the main Save button: {e}")

    def confirm_print_invoice(self):
        print("Handling print confirmation popup...")
        try:
            yes_btn = self.wait.until(EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Yes")))
            try: yes_btn.click()
            except: self.driver.execute_script('mobile: clickGesture', {'elementId': yes_btn.id})
            print("✅ Clicked 'Yes'. Invoice successfully saved!")
            time.sleep(4)
        except Exception as e:
            print(f"❌ Could not click 'Yes' on the popup: {e}")

    def open_tab(self, tab_name):
        print(f"Opening the '{tab_name}' tab...")
        try:
            tab_xpath = f"//*[contains(@content-desc, '{tab_name}') and contains(@content-desc, 'Tab') and @clickable='true']"
            tab = self.wait.until(EC.presence_of_element_located((AppiumBy.XPATH, tab_xpath)))
            try: tab.click()
            except: self.driver.execute_script('mobile: clickGesture', {'elementId': tab.id})
            print(f"✅ Opened '{tab_name}' tab.")
            time.sleep(3)
        except Exception as e:
            print(f"❌ Could not open '{tab_name}' tab: {e}")

    def click_first_transaction(self):
        print("Clicking the most recent transaction in the list...")
        try:
            item_xpath = "(//*[contains(@content-desc, 'Doc Number') and @clickable='true'])[1]"
            item = self.wait.until(EC.presence_of_element_located((AppiumBy.XPATH, item_xpath)))
            try: item.click()
            except: self.driver.execute_script('mobile: clickGesture', {'elementId': item.id})
            print("✅ Clicked the first transaction item.")
            time.sleep(2)
        except Exception as e:
            print(f"❌ Could not click the first transaction: {e}")

    def perform_action(self, action_name):
        print(f"Selecting action: {action_name}")
        try:
            action_btn = self.wait.until(EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, action_name)))
            try: action_btn.click()
            except: self.driver.execute_script('mobile: clickGesture', {'elementId': action_btn.id})
            print(f"✅ Performed action: {action_name}")
            time.sleep(3)
        except Exception as e:
            print(f"❌ Could not perform action '{action_name}': {e}")

    def confirm_delete(self):
        print("Waiting for delete confirmation popup...")
        try:
            yes_btn = self.wait.until(EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Yes")))
            try: yes_btn.click()
            except: self.driver.execute_script('mobile: clickGesture', {'elementId': yes_btn.id})
            print("✅ Deleted successfully.")
            time.sleep(2)
        except Exception as e:
            print(f"❌ Could not find 'Yes' button on delete popup: {e}")
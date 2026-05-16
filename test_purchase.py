import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestSpreePurchase:
    def setup_method(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 20)

    def teardown_method(self):
        self.driver.quit()

    def test_buy_product_fail_case(self):
        try:
            # 1.site
            self.driver.get("https://demo.spreecommerce.org/us/en")

            # 2. select the product
            product = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, 'automatic-espresso-machine')]")))
            product.click()

            # 3. 'Add to Cart'
            add_to_cart_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Add to Cart')]")))
            add_to_cart_btn.click()

            # 4. Checkout
            checkout_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Checkout')]")))
            checkout_btn.click()

            # page load time
            import time
            time.sleep(5)

            # 5. title
            actual_title = self.wait.until(
                EC.presence_of_element_located((By.TAG_NAME, "h3"))).text

            # --- give wrong spelling ---
            expected_title = "Expres Checkut"


            assert actual_title == expected_title, f"Spelling Mismatch! Found: '{actual_title}', Expected: '{expected_title}'"

        except AssertionError as e:
            #screenshot
            self.driver.save_screenshot("spelling_fail_screenshot.png")
            print(f"\nTest Failed as expected due to Spelling Mistake: {e}")
            raise e
        except Exception as e:
            self.driver.save_screenshot("system_error.png")
            raise e

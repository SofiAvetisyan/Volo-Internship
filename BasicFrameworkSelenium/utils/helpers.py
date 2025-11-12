from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random
import string


class Helper:

    def __init__(self, driver, logger=None):
        self.driver = driver
        self.logger = logger

    def find_element(self, locator_tuple):
        locator, desc = locator_tuple
        try:
            elem = WebDriverWait(self.driver, 60).until(
                EC.visibility_of_element_located(locator)
            )
            self.logger.info(f"Found element: {desc}")
            return elem
        except Exception as e:
            self.logger.error(f"Could not find element: {desc} | {e}")
            return None

    def find_element_and_click(self, locator_tuple):
        elem = self.find_element(locator_tuple)
        if elem:
            try:
                elem.click()
                self.logger.info(f"Clicked on: {locator_tuple[1]}")
            except Exception as e:
                self.logger.error(f"Failed to click on {locator_tuple[1]} | {e}")

    def find_element_send_keys(self, locator_tuple, text):
        elem = self.find_element(locator_tuple)
        if elem:
            try:
                elem.clear()
                elem.send_keys(text)
                self.logger.info(f"Typed into {locator_tuple[1]}: {text}")
            except Exception as e:
                self.logger.error(f"Could not type into {locator_tuple[1]} | {e}")

    def generate_random_text(max_length=10):
        length = random.randint(1, max_length)  
        letters = string.ascii_letters  
        return ''.join(random.choice(letters) for _ in range(length))
from selenium.webdriver.common.by import By
from utils.helpers import Helper
from utils import config

class LoginPage(Helper):

    btn_close = ((By.XPATH, "//button[contains(@class,'p-growl-icon-close')]//span[contains(@class,'pi-times')]"), "Close")
    btn_filters = ((By.XPATH, "//div[contains(@class,'show-filters')]//button[@data-testid='Filters']"), "Filters")
    btn_login = ((By.XPATH, "//button[@data-testid='topbar-msal-login']"), "Login button")
    txt_email = ((By.ID, "signInName"), "Email field")
    txt_password = ((By.ID, "password"), "Password field")
    btn_next = ((By.ID, "next"), "Next button")

    def __init__(self, driver, logger):
        super().__init__(driver)
        self.logger = logger 

    def login(self):
        try:
            self.find_element_and_click(self.btn_close)
            self.find_element_and_click(self.btn_filters)
            self.find_element_and_click(self.btn_login)
            self.find_element_send_keys(self.txt_email, config.email_data)
            self.find_element_send_keys(self.txt_password, config.password_data)
            self.find_element_and_click(self.btn_next)
            self.logger.info("Login flow executed successfully.")
        except Exception as e:
            self.logger.error(f"Login test failed: {e}")
            raise
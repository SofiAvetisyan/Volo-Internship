from selenium.webdriver.common.by import By
from utils.helpers import Helper


class CreatedPage(Helper):
    
    header_title = ((By.XPATH, "//h1[@class='view-header__location']"), "Header title") 

    def is_correct_assignment_displayed(self) -> bool:
        try:
            elem = self.find_element(self.header_title)
            if elem and elem.text.strip():  
                return True
            return False
        except Exception:
            return False
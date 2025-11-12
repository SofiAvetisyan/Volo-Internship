from utils.helpers import Helper
from selenium.webdriver.common.by import By

class DashboardPage(Helper):
   
    btn_doa = ((By.XPATH, "//i[@class='icon-opportunities']"), "DoA button")
    btn_new_assignment = ((By.XPATH, "//button[@data-testid='topbar-msal-newDoa']"), "New Assignment button")

    def dashboard(helper):

        helper.find_element_and_click(DashboardPage.btn_doa)
        helper.find_element_and_click(DashboardPage.btn_new_assignment)


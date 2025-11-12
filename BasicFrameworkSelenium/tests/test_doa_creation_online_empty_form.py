from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.doa_creation_online_page import OnlinePage
from pages.created_page import CreatedPage
from utils import test_data

def test_create_online_empty_form(driver, logger):

    login_page = LoginPage(driver, logger)
    dashboard = DashboardPage(driver, logger)
    online_page = OnlinePage(driver, logger)
    created_page = CreatedPage(driver, logger)

    login_page.login()
    dashboard.dashboard()
    online_page.fill_online_empty_form(test_data.num)
    assert created_page.is_correct_assignment_displayed(), "The created assignment header is incorrect"
    logger.info("Test 'test_doa_creation_online_empty_form' completed successfully.")
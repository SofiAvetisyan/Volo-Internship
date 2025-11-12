from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.doa_creation_onsite_page import OnsitePage
from pages.created_page import CreatedPage
from utils import test_data


def test_create_onsite(driver, logger):

    login_page = LoginPage(driver, logger)
    dashboard = DashboardPage(driver, logger)
    onsite_page = OnsitePage(driver, logger)
    created_page = CreatedPage(driver, logger)

    login_page.login()
    dashboard.dashboard()
    onsite_page.fill_onsite(test_data.num)
    assert created_page.is_correct_assignment_displayed(), "The created assignment header is incorrect"
    logger.info("Test 'test_doa_creation_onsite' completed successfully.")
    
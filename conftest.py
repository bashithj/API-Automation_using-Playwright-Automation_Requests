import pytest
import requests
from faker import Faker
from playwright.sync_api import Playwright, sync_playwright

from utils.dataprovider import load_credentials
fake = Faker() 




@pytest.fixture(scope="session")
def browser_instance(playwright: Playwright):
    """Launches the actual browser binary."""
    browser = playwright.chromium.launch(headless=False)
    yield browser
    browser.close()

@pytest.fixture(scope="session")
def browser_context(browser_instance):
    """Creates an isolated session (context)."""
    context = browser_instance.new_context()
    yield context
    context.close()

@pytest.fixture(scope="function")
def page(browser_context):
    """Creates a specific tab (page) within the context."""
    page = browser_context.new_page()
    yield page
    page.close()

 
@pytest.fixture(scope="function")
def login_page(page):
    from pages.loginpage import loginpage
    return loginpage(page)

@pytest.fixture(scope="session")
def base_url():
    return "https://practicetestautomation.com/practice-test-login/"


@pytest.fixture(scope="session")   
def read_config():
    from utils.dataprovider import load_json_data
    return load_json_data("config.json")

@pytest.fixture(scope="function")
def logout_page(page):  
    from pages.logoutpage import logoutpage
    return logoutpage(page)


#---------------- ORANGE HRM FIXTURES ----------------#

# Loading ORANGE HRM Base url and credentials from JSON

@pytest.fixture(scope="session")
def orangehrm_credentials():
    from utils.dataprovider import load_credentials
    return load_credentials("qa")

@pytest.fixture(scope="session")
def orangehrm_credentials1():
    from utils.dataprovider import load_credentials1
    return load_credentials1()


# Orange HRM Login Page Fixture

@pytest.fixture(scope="function")
def login_page_orangehrm(page):
    from pages.loginorangehrm import LoginPageOrangeHRM
    return LoginPageOrangeHRM(page)

# Orange HRM Dashboard Page Fixture
@pytest.fixture(scope="function")
def dashboard_page_orangehrm(page):
    from pages.dashboardorangehrm import DashboardOrangeHRM
    return DashboardOrangeHRM(page)

# Orange HRM Admin Page Fixture
@pytest.fixture(scope="function")
def admin_page_orangehrm(page):
    from pages.adminorangehrm import AdminOrangeHRM
    return AdminOrangeHRM(page)





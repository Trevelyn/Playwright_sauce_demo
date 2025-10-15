import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage

@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

@pytest.fixture(scope="function")
def login(page):
    loginpage = LoginPage(page)
    loginpage.open()
    loginpage.login("standard_user", "secret_sauce")
    yield page


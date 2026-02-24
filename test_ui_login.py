import pytest
import playwright.sync_api as pw
from playwright.sync_api import Page, expect
import json
import re

test_data = [{
    "name": "John Doe",
    "email": "john.doe@example.com",
    "phone": "1234567890",
    "address": "123 Main Street"
},
{
    "name": "Jane Smith",
    "email": "jane.smith@example.com",
    "phone": "0987654321",
    "address": "456 Oak Avenue"
}]

url = "https://testautomationpractice.blogspot.com/"

@pytest.fixture(scope="session")
def browser_fixture(playwright: pw.Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()
    browser.close()


@pytest.mark.parametrize("test_data", test_data)
def test_ui_textboxes_interaction(test_data,browser_fixture):
    page = browser_fixture
    page.goto(url)
    expect(page).to_have_title(re.compile("Testing Practice$"))
    page.wait_for_selector('#name')
    page.locator('#name').fill(test_data["name"])
    page.locator("#email").fill(test_data["email"])
    page.locator("#phone").fill(test_data["phone"])
    page.locator("#textarea").fill(test_data["address"])
    

#@pytest.mark.skip
def test_ui_radio_button_interaction(browser_fixture):
    page = browser_fixture
    radio_button = page.locator("//input[@value='male']")
    radio_button.check()
    expect(radio_button).to_be_checked()

    checkboxes = page.locator("div>[type='checkbox']")
    checkboxes_count = checkboxes.all()

    for checkbox in checkboxes_count:
        checkbox.check()
        expect(checkbox).to_be_checked()
        page.wait_for_timeout(2000)
    
    for checkbox in checkboxes_count:
        if checkbox.is_checked():
            checkbox.uncheck()
            expect(checkbox).not_to_be_checked()
            print(checkbox)
            print("------")
        else:
            checkbox.check()
            expect(checkbox).to_be_checked()
            print(checkbox)
            page.wait_for_timeout(2000)




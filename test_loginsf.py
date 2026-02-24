
from playwright.sync_api import sync_playwright, expect, Page, Playwright
import pytest
from dotenv import load_dotenv

# Creating Login Test Case
def test_login(page: Page):
    load_dotenv()  # Load environment variables from .env file
    url = "https://platform-dream-1695.lightning.force.com/lightning/page/home"  # Replace with actual login URL
    username = "bashithj-hkwy@force.com"  # Replace with actual username or fetch from env
    password = "Password123"  # Replace with actual password or fetch from env

    # Navigate to the login page
    page.goto(url)

    # Fill in the username and password fields
    page.locator('input[name="username"]').fill(username)
    page.locator('#password').fill(password)

    # Click the login button
    page.locator('#Login').click()

    # Remind me later handling (if applicable)
    if page.locator('text=Remind Me Later').is_visible():
        page.locator('text=Remind Me Later').click()

    # Verify successful login by checking for a specific element on the landing page
    expect(page.get_by_text('Welcome, Bashith')).to_be_visible()  
    
    page.screenshot(path="login_success.png")  # Capture screenshot after successful login

    #page.close()



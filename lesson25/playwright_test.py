import allure
import pytest
from playwright.sync_api import expect

@pytest.fixture
def page(playwright):
    # browser = playwright.chromium.launch(headless=False, args=['--start-maximized'])
    browser = playwright.chromium.launch()
    c = browser.new_context(no_viewport=True)
    page = c.new_page()
    yield page
    c.close()
    browser.close()

@allure.description('Description for allure framework')
def test_playwright(page):
    page.goto('https://demoqa.com/text-box')
    full_name_field = page.locator('#userName')
    email_field = page.locator('#userEmail')
    submit_button = page.locator('#submit')

    full_name_field.fill('Mike')
    submit_button.click()
    expect(full_name_field).to_have_value('Mike')
    expect(email_field).to_be_empty()

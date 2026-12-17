import time

import allure
import pytest
from selenium.webdriver.chrome.webdriver import WebDriver

from page import BooksPage, ProgressBarPage


# @pytest.fixture
# def browser_selenium():
#     browser = WebDriver()
#     time.sleep(3)
#     browser.maximize_window()
#     browser.implicitly_wait(10)
#     yield browser
#     browser.close()


@pytest.fixture
def browser_playwright(playwright, request: pytest.FixtureRequest):
    # browser = playwright.chromium.launch(headless=False, args=['--start-maximized'], slow_mo=1000)
    browser = playwright.chromium.launch()
    c = browser.new_context(no_viewport=True)
    page = c.new_page()
    yield page
    if hasattr(request.node, "rep_call"):
        page.screenshot(path=f"screenshots/{request.node.name}.png")
    c.close()
    browser.close()


# def test_books_page(browser_selenium):
#     page = BooksPage(browser_selenium)
#     # page.fill_search_box("You Don't Know JS")
#     books = page.build_books_table()
#     page = page.click_to_book("You Don't Know JS")
#     # assert page
#     time.sleep(3)

@allure.feature('Progress bar')
def test_progress_bar_page(browser_playwright):
    page = ProgressBarPage(browser_playwright)

    page.is_available_reset_button(False)
    page.is_available_start_stop_button(True)
    assert '0%' == page.get_progress()
    assert 'Start' == page.get_start_stop_status()

    page.click_start_stop_button()
    assert 'Stop' == page.get_start_stop_status()

    page.click_start_stop_button()
    assert 'Start' == page.get_start_stop_status()
    assert '0%' != page.get_progress()

    page.click_start_stop_button()

    while page.get_progress() != '100%':
        page.wait_full_progress()

    page.is_available_start_stop_button(False)
    page.is_available_reset_button(True)

    page.click_reset_button()

    page.is_available_reset_button(False)
    page.is_available_start_stop_button(True)
    assert '0%' == page.get_progress()
    assert 'Start' == page.get_start_stop_status()




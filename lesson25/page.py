import logging
import time

import allure
from playwright._impl.page import Page
from playwright.sync_api import expect
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from selector import BOOKS_SEARCH_BOX, BOOKS_TABLE_HEADER_PATTERN, BASE_ENDPOINT


class BooksTable:
    def __init__(self, image, title, href, author, publisher):
        self.image = image
        self.title = title
        self.href = href
        self.author = author
        self.publisher = publisher

    def __repr__(self):
        return f'{self.title} by {self.author} on {self.publisher} with ref {self.href}'


class BasePage:
    def __init__(self, driver):
        self.driver = driver
    def get_page_title(self):
        return self.driver.title

class BookInfoPage:
    def __init__(self, browser):
        self.browser = browser


class BooksPage:

    def __init__(self, browser):
        self.browser = browser
        self.endpoint = 'books'
        self.browser.get(BASE_ENDPOINT + self.endpoint)
        self.search_box = browser.find_element(By.ID, BOOKS_SEARCH_BOX)
        self.sort_title = browser.find_element(BOOKS_TABLE_HEADER_PATTERN[0],
                                               BOOKS_TABLE_HEADER_PATTERN[1].format('Title'))
        self.sort_author = browser.find_element(BOOKS_TABLE_HEADER_PATTERN[0],
                                                BOOKS_TABLE_HEADER_PATTERN[1].format('Author'))
        self.sort_publisher = browser.find_element(BOOKS_TABLE_HEADER_PATTERN[0],
                                                   BOOKS_TABLE_HEADER_PATTERN[1].format('Publisher'))

        self.table_books = self.build_books_table()

    def build_books_table(self):
        table = self.browser.find_element(By.XPATH, '//*[@id="root"]/div/div/div/div[2]/div[1]/div[2]/table/tbody')
        rows = table.find_elements(By.TAG_NAME, 'tr')
        books = []
        for row in rows:
            cells = row.find_elements(By.TAG_NAME, 'td')
            image = cells[0].find_element(By.TAG_NAME, 'img').get_attribute('src')
            ref = cells[1].find_element(By.TAG_NAME, 'a').get_attribute('href')
            title = cells[1].find_element(By.TAG_NAME, 'a').text
            author = cells[2].text.strip()
            publisher = cells[3].text.strip()
            books.append(BooksTable(image, title, ref, author, publisher))
        return books

    def fill_search_box(self, search_text):
        self.search_box.send_keys(search_text)

    def click_to_book(self, title):
        for book in self.build_books_table():
            if title == book.title:
                self.browser.get(book.href)
                return BookInfoPage(self.browser)
        logging.warning(f'Book {title} not found')
        return self


class ProgressBarPage:
    def __init__(self, browser_page: Page):
        self.page = browser_page
        self.page.goto(BASE_ENDPOINT + 'progress-bar')
        self.start_stop_button = self.page.locator(selector='#startStopButton')
        self.reset_button = self.page.locator('#resetButton')
        self.progress_bar = self.page.get_by_role('progressbar')

    @allure.step('Click start/stop button')
    def click_start_stop_button(self):
        self.start_stop_button.click()
        self.page.screenshot()

    @allure.step('Click reset button')
    def click_reset_button(self):
        self.reset_button.click()

    def get_start_stop_status(self):
        return self.start_stop_button.text_content()

    @allure.step('Get progress value')
    def get_progress(self):
        return self.progress_bar.text_content()

    def is_available_reset_button(self, available: bool):
        ProgressBarPage._is_available_button(self.reset_button, available)
        # return self.reset_button.is_visible(3)

    def is_available_start_stop_button(self, available: bool):
        ProgressBarPage._is_available_button(self.start_stop_button, available)
        # return self.start_stop_button.is_visible(3)

    def wait_full_progress(self):
        self.page.wait_for_selector('#resetButton', timeout=30000)

    @staticmethod
    def _is_available_button(button, available: bool):
        if available:
            expect(button).to_be_visible()
        else:
            expect(button).not_to_be_visible()
            # expect(button).not_to_be_disabled()
            # wsl 2.0
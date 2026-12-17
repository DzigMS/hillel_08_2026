from selenium.webdriver.common.by import By


BASE_ENDPOINT = 'https://demoqa.com/'
BOOKS_SEARCH_BOX = 'searchBox'
BOOKS_TABLE_HEADER_PATTERN = (By.XPATH, "//table//*[text()='{}']")
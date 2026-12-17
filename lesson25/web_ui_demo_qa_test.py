import time

import allure
import pytest
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By

NAME_PATTERN = 'Name:{}'
MESSAGE_PATTERN = 'You have done a {} click'

@pytest.fixture
def browser():
    browser = WebDriver()
    time.sleep(3)
    browser.maximize_window()
    browser.implicitly_wait(10)
    yield browser
    browser.close()

def test_text_box(browser):
    browser.get('https://demoqa.com/text-box')

    user_name = "Test User"
    user_email = 'test@test.com'

    full_name_field = browser.find_element(By.ID, 'userName')
    email_field = browser.find_element(By.ID, 'userEmail')
    submit_button = browser.find_element(By.ID, 'submit')
    full_name_field.send_keys(user_name)
    email_field.send_keys(user_email)
    submit_button.click()

    name = browser.find_element(By.ID, 'name')
    email = browser.find_element(By.ID, 'email')

    assert name.text == NAME_PATTERN.format(user_name)
    assert user_email in email.text

@allure.description('Test buttons page')
def test_buttons(browser):
    browser.get('https://demoqa.com/buttons')
    click_me_button = browser.find_element(By.XPATH, "//button[text()='Click Me']")
    double_click_button = browser.find_element(By.XPATH, "//button[text()='Double Click Me']")
    right_click_button = browser.find_element(By.XPATH, "//button[text()='Right Click Me']")

    # click_me_button.click()

    action = ActionChains(browser)
    # action.click(click_me_button).perform()
    # action.double_click(double_click_button).perform()
    # action.context_click(right_click_button).perform()
    action.click(click_me_button).double_click(double_click_button).context_click(right_click_button).perform()
    # time.sleep(5)

    click_message = browser.find_element(By.ID, "dynamicClickMessage")
    double_click_message = browser.find_element(By.ID, "doubleClickMessage")
    right_click_message = browser.find_element(By.ID, "rightClickMessage")

    assert click_message.text == MESSAGE_PATTERN.format('dynamic')
    assert right_click_message.text == MESSAGE_PATTERN.format('right')
    assert double_click_message.text == MESSAGE_PATTERN.format('double')


def test_alert(browser):
    # browser.get('https://demoqa.com/alerts')
    # browser.find_element(By.ID, "alertButton").click()
    # alert = browser.switch_to.alert
    # print(alert)
    # time.sleep(3)
    # alert.accept()
    # browser.get('https://qauto2.forstudy.space/')
    browser.get('https://guest:welcome2qauto@qauto2.forstudy.space')
    # alert = browser.switch_to.alert
    # alert = Alert(browser)
    # print(alert)
    time.sleep(3)
    # alert.send_keys('login')
    # time.sleep(3)

@allure.description('Empty new test')
@allure.title('Human readable test title')
def test_true():
    assert False

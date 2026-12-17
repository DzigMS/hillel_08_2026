import time

from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By

emails = ['123', '123@fasd', 'valid@email.com']

browser = WebDriver()
time.sleep(3)
browser.maximize_window()
browser.get('https://demoqa.com/text-box')
time.sleep(5)

full_name_field = browser.find_element(By.ID, 'userName')
email_field = browser.find_element(By.ID, 'userEmail')
submit_button = browser.find_element(By.ID, 'submit')

full_name_field.send_keys('Mike Mike')
time.sleep(2)

for email in emails:
    email_field.clear()
    email_field.send_keys(email)
    time.sleep(3)

submit_button.click()

time.sleep(5)
browser.quit()
# browser.get()


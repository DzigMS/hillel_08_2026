import time

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as context:
    browser = context.chromium.launch(headless=False, args=['--start-maximized'])
    c = browser.new_context(no_viewport=True)
    page = c.new_page()

    page.goto('https://demoqa.com/text-box')
    print(page.title())
    # time.sleep(3)

    full_name_field = page.locator('#userName')
    email_field = page.locator('#userEmail')
    submit_button = page.locator('#submit')

    full_name_field.fill('Mike')
    submit_button.click()
    # full_name_field.select_option('first')
    # expect(full_name_field).to_be_empty()
    assert not full_name_field.input_value()
    time.sleep(2)

    browser.close()
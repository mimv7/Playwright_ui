# Откроет страницу https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration
# Заполнит поле "Email" значением "user.name@gmail.com"
# Заполнит поле "Username" значением "username"
# Заполнит поле "Password" значением "password"
# Нажмет на кнопку "Registration". После нажатия кнопки "Registration" произойдет редирект на страницу "Dashboard"
# Проверит, что на странице "Dashboard" отображается заголовок "Dashboard"
# Файл со скриптом должен называться: playwright_registration.py

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    browse = playwright.chromium.launch(headless=False)
    page = browse.new_page()
    page.goto('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration')

    registration_email_input = page.get_by_test_id('registration-form-email-input').locator('input')
    registration_email_input.fill('user.name@gmail.com')
    print('registration_email_input')

    registration_username_input = page.get_by_test_id('registration-form-username-input').locator('input')
    registration_username_input.fill('username')
    print('registration_username_input')

    registration_password_input = page.get_by_test_id('registration-form-password-input').locator('input')
    registration_password_input.fill('password')
    print('registration_password_input')

    registration_button = page.get_by_test_id('registration-page-registration-button')
    registration_button.click()
    print('registration_button click')

    dashboard_toolbar_title_text = page.get_by_test_id('dashboard-toolbar-title-text')
    expect(dashboard_toolbar_title_text).to_be_visible()
    expect(dashboard_toolbar_title_text).to_have_text('Dashboard')





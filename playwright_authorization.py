# Необходимо написать скрипт, который откроет страницу https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login
# Заполнит поле "Email" значением user.name@gmail.com
# Заполнит поле "Password" значением password
# Нажмет на кнопку "Login"
# Проверит наличие алерта с текстом "Wrong email or password"


from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login',
              wait_until='networkidle')

    email_input = page.get_by_test_id('login-form-email-input').locator('input')
    email_input.fill('user.name@gmail.com')
    print('Заполнил поле "Email" значением user.name@gmail.com')

    password_input = page.get_by_test_id('login-form-password-input').locator('input')
    password_input.fill('password')
    print('Заполнил поле "Password" значением password')

    login_button = page.get_by_test_id('login-page-login-button')
    login_button.click()
    print('Нажали на кнопку "Login"')


    banner_wrong_email_or_password = page.get_by_test_id('login-page-wrong-email-or-password-alert')
    expect(banner_wrong_email_or_password).to_be_visible()
    print('Проверил наличие алерта')
    expect(banner_wrong_email_or_password).to_have_text('Wrong email or password')
    print('Проверил наличие алерта с текстом "Wrong email or password"')

    page.wait_for_timeout(5000)
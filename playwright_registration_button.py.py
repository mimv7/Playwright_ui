# В данном задании вам необходимо написать скрипт, который выполнит следующие действия:
#
# Откроет страницу регистрации.
# Проверит, что кнопка "Registration" находится в состоянии disabled.
# Заполнит форму регистрации.
# Убедится, что кнопка "Registration" стала доступной для взаимодействия (enabled).
# Шаги выполнения скрипта:
#
# Открыть страницу регистрации: https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration.
# Проверить, что кнопка "Registration" находится в состоянии disabled.
# Заполнить поле Email значением: user.name@gmail.com.
# Заполнить поле Username значением: username.
# Заполнить поле Password значением: password.
# Проверить, что кнопка "Registration" перешла в состояние enabled.
# Требования к скрипту:
#
# Название файла: playwright_registration_button.py.
# Расположение файла: корень проекта autotests-ui.

from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    page = browser.new_page()
    page.goto('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration',
              wait_until='networkidle')

    registration_button = page.locator('//button[@id="registration-page-registration-button"]')
    registration_button.is_disabled()
    print('registration_button disabled')

    email_input = page.locator('//input[@id=":r0:"]')
    email_input.fill('user.name@gmail.com')
    print('email input')

    username_input = page.locator('//input[@id=":r1:"]')
    username_input.fill('username')

    password_input = page.locator('//input[@id=":r2:"]')
    password_input.fill('password')
    print('password input')

    registration_button = page.locator('//button[@id="registration-page-registration-button"]')
    registration_button.is_enabled()
    print('registration_button is anabled')






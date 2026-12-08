from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False) #запускаем браузер Chromium в видимом режиме (headless=False).
    # Это означает, что мы увидим, как браузер открывается и работает.
    page = browser.new_page() #открываем новую страницу для работы. Playwright может работать с несколькими страницами
    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login") # Переходим на нужную страницу

    email_input = page.locator('//div[@data-testid="login-form-email-input"]//div//input')
    email_input.fill("user.name@gmail.com") #заполняет поле текстом "user@gmail.com".
    print('Заполним поле "Email" значением user.name@gmail.com')

    password_input = page.locator('//div[@data-testid="login-form-password-input"]//div//input')
    password_input.fill("password")
    print('Заполним поле "Password" значением password')

    login_button = page.locator('//button[@data-testid="login-page-login-button"]')
    login_button.click()
    print('Нажимаем на кнопку "Login"')

    wrong_email_or_password_alert = page.locator('//div[@data-testid="login-page-wrong-email-or-password-alert"]')
    expect(wrong_email_or_password_alert).to_be_visible()
    expect(wrong_email_or_password_alert).to_have_text("Wrong email or password")
    print('Проверка прошла успешно: сообщение об ошибке отображается корректно!')

    page.wait_for_timeout(5000)


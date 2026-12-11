from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    browse = playwright.chromium.launch(headless=False)
    page = browse.new_page()
    page.goto('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration')

    registration_button = page.locator('//button[@id="registration-page-registration-button"]')
    expect(registration_button).to_be_disabled()
    print('registration_button to_be_disabled')

    email_registration_input = page.get_by_test_id('registration-form-email-input').locator('input')
    email_registration_input.focus()
    for symbol in 'user@gmail.com':
        page.keyboard.press(symbol)

    page.evaluate("""const title = document.querySelector('[data-testid="authentication-ui-course-title-text"]');
if (title) {
    title.textContent = 'New text';
}
""")

    page.wait_for_timeout(5000)


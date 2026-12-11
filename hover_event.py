from playwright.sync_api import sync_playwright, Response,Request


def log_request(request:Request):
    print(f'Request: {request.url}')

def log_response(response:Response):
    print(f'Response: {response.url} {response.status}')

with sync_playwright() as playwright:
    browse = playwright.chromium.launch()
    page = browse.new_page()
    page.on('request', log_request)
    page.on('response', log_response)

    page.goto('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login')

    registration_link = page.locator('//a[@data-testid="login-page-registration-link"]')
    registration_link.hover()
    print('registration_link hover')

    page.on('request',log_request)
    page.on('response',log_response)


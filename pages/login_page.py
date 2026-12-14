
from playwright.sync_api import Page, expect


class LoginPage:

    def __init__(self, page: Page):
        self.page = page

    def navigate(self):
        self.page.goto(
            "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
        )

    def verify_login_page(self):
        expect(self.page).to_have_title("OrangeHRM")

    def login(self, username, password):
        self.page.locator("input[name='username']").fill(username)
        self.page.locator("input[name='password']").fill(password)
        self.page.locator("button[type='submit']").click()
    def verify_invalid_login(self):
        error_message = self.page.locator(
            ".oxd-alert-content-text"
        )
        expect(error_message).to_be_visible()
        expect(error_message).to_have_text("Invalid credentials")
    def verify_invalid_login(self):
        error_message = self.page.locator(
            ".oxd-alert-content-text"
        )
        expect(error_message).to_be_visible()
        expect(error_message).to_have_text("Invalid credentials")
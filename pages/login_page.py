from utils.config import BASE_URL


class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username = page.locator("#username")
        self.password = page.locator("#password")
        self.submit = page.get_by_role("button", name="Login")
        self.flash = page.locator("#flash")
        self.logout_link = page.get_by_role("link", name="Logout")

    def open(self):
        self.page.goto(f"{BASE_URL}/login")

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.submit.click()

    def message(self):
        return self.flash.inner_text()

    def logout(self):
        self.logout_link.click()

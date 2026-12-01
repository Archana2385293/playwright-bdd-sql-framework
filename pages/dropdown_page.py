from utils.config import BASE_URL


class DropdownPage:
    def __init__(self, page):
        self.page = page
        self.dropdown = page.locator("#dropdown")

    def open(self):
        self.page.goto(f"{BASE_URL}/dropdown")

    def select(self, label):
        self.dropdown.select_option(label=label)

    def selected_text(self):
        return self.dropdown.locator("option:checked").inner_text()

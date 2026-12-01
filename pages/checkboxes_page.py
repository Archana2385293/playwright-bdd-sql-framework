from utils.config import BASE_URL


class CheckboxesPage:
    def __init__(self, page):
        self.page = page
        self.boxes = page.locator("#checkboxes input[type=checkbox]")

    def open(self):
        self.page.goto(f"{BASE_URL}/checkboxes")

    def set_checked(self, index, checked):
        self.boxes.nth(index).set_checked(checked)

    def is_checked(self, index):
        return self.boxes.nth(index).is_checked()

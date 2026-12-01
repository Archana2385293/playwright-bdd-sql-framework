from utils.config import BASE_URL


class DynamicElementsPage:
    """Add/Remove Elements page."""

    def __init__(self, page):
        self.page = page
        self.add_button = page.get_by_role("button", name="Add Element")
        self.delete_buttons = page.locator("button.added-manually")

    def open(self):
        self.page.goto(f"{BASE_URL}/add_remove_elements/")

    def add(self, times):
        for _ in range(times):
            self.add_button.click()

    def delete_one(self):
        self.delete_buttons.first.click()

    def count(self):
        return self.delete_buttons.count()

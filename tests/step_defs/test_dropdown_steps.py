import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from pages.dropdown_page import DropdownPage

scenarios("dropdown.feature")


@pytest.fixture
def dropdown_page(page):
    return DropdownPage(page)


@given("I am on the dropdown page")
def open_page(dropdown_page):
    dropdown_page.open()


@when(parsers.parse('I choose "{option}" from the list'))
def choose(dropdown_page, option):
    dropdown_page.select(option)


@then(parsers.parse('"{option}" should be selected'))
def check_selected(dropdown_page, option):
    assert dropdown_page.selected_text() == option

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from pages.checkboxes_page import CheckboxesPage

scenarios("checkboxes.feature")


@pytest.fixture
def checkboxes_page(page):
    return CheckboxesPage(page)


@given("I am on the checkboxes page")
def open_page(checkboxes_page):
    checkboxes_page.open()


@when(parsers.parse("I tick checkbox {number:d}"))
def tick(checkboxes_page, number):
    checkboxes_page.set_checked(number - 1, True)


@when(parsers.parse("I untick checkbox {number:d}"))
def untick(checkboxes_page, number):
    checkboxes_page.set_checked(number - 1, False)


@then(parsers.parse("checkbox {number:d} should be checked"))
def is_checked(checkboxes_page, number):
    assert checkboxes_page.is_checked(number - 1)


@then(parsers.parse("checkbox {number:d} should be unchecked"))
def is_unchecked(checkboxes_page, number):
    assert not checkboxes_page.is_checked(number - 1)

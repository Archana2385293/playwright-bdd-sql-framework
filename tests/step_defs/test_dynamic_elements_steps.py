import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from pages.elements_page import DynamicElementsPage

scenarios("dynamic_elements.feature")


@pytest.fixture
def elements_page(page):
    return DynamicElementsPage(page)


@given("I am on the add and remove elements page")
def open_page(elements_page):
    elements_page.open()


@when(parsers.parse("I add {count:d} elements"))
def add_elements(elements_page, count):
    elements_page.add(count)


@when(parsers.parse("I delete {count:d} element"))
def delete_elements(elements_page, count):
    for _ in range(count):
        elements_page.delete_one()


@then(parsers.parse("{count:d} elements should be present"))
def check_count(elements_page, count):
    assert elements_page.count() == count

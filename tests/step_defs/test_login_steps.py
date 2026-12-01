import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from pages.login_page import LoginPage
from utils.config import BASE_URL, VALID_PASSWORD, VALID_USER

scenarios("login.feature")


@pytest.fixture
def login_page(page):
    return LoginPage(page)


@given("I am on the login page")
def open_login_page(login_page):
    login_page.open()


@given("I log in with the valid credentials")
@when("I log in with the valid credentials")
def login_valid(login_page):
    login_page.login(VALID_USER, VALID_PASSWORD)


@when(parsers.re(r'I log in as "(?P<username>.*)" with password "(?P<password>.*)"'))
def login_with(login_page, username, password):
    login_page.login(username, password)


@when("I log out")
def logout(login_page):
    login_page.logout()


@then(parsers.parse('I should see the message "{text}"'))
def check_message(login_page, text):
    assert text in login_page.message()


@then("I should be in the secure area")
def in_secure_area(page):
    assert page.url == f"{BASE_URL}/secure"

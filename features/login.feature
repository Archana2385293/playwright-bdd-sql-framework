@ui
Feature: Secure area login
  As a registered user
  I want to log in and out
  So that only I can reach the secure area

  @smoke
  Scenario: Valid user logs in
    Given I am on the login page
    When I log in with the valid credentials
    Then I should see the message "You logged into a secure area!"
    And I should be in the secure area

  Scenario Outline: Invalid credentials are rejected
    Given I am on the login page
    When I log in as "<username>" with password "<password>"
    Then I should see the message "<message>"

    Examples:
      | username  | password             | message                  |
      | wronguser | SuperSecretPassword! | Your username is invalid! |
      | tomsmith  | wrongpassword        | Your password is invalid! |
      |           |                      | Your username is invalid! |

  Scenario: User logs out
    Given I am on the login page
    And I log in with the valid credentials
    When I log out
    Then I should see the message "You logged out of the secure area!"

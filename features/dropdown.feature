@ui
Feature: Dropdown list

  @smoke
  Scenario Outline: Choosing an option
    Given I am on the dropdown page
    When I choose "<option>" from the list
    Then "<option>" should be selected

    Examples:
      | option   |
      | Option 1 |
      | Option 2 |

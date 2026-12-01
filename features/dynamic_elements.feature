@ui
Feature: Add and remove elements

  Scenario: Add several elements and remove one
    Given I am on the add and remove elements page
    When I add 3 elements
    And I delete 1 element
    Then 2 elements should be present

  Scenario: Page starts with no elements
    Given I am on the add and remove elements page
    Then 0 elements should be present

@ui
Feature: Checkboxes

  Scenario: Default state of the two checkboxes
    Given I am on the checkboxes page
    Then checkbox 1 should be unchecked
    And checkbox 2 should be checked

  Scenario: Toggle both checkboxes
    Given I am on the checkboxes page
    When I tick checkbox 1
    And I untick checkbox 2
    Then checkbox 1 should be checked
    And checkbox 2 should be unchecked

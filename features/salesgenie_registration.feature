Feature: Salesgenie Registration Form

  Scenario: Fill registration form fields
    Given I navigate to the Salesgenie registration page
    When I fill in "First and Last Name" with "Kuldeep Singh"
    And I fill in "Username" with "testmu"
    And I fill in "Email Address" with "kuldeeps@testmuai.com"
    And I fill in "Phone" with "(111) 111-1111"
    Then the form should be filled successfully

Feature: Login Feature

@daily @released4run
Scenario: Valid login test
  Given user is on login page
  When user enters valid credentials
  Then user should be logged in successfully
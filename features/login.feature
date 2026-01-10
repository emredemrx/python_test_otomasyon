Feature: SauceDemo Login

  Background:
    Given User is on the login page
    When User enters username "standard_user"
    When User enters password "secret_sauce"
    When User clicks on the login button

  Scenario: Open SauceDemo login page
    Then User should be redirected to the homepage
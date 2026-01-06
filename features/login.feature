Feature: SauceDemo Login & Cart Tests

  Background:
    Given User is on the login page
    When User enters username "standard_user"
    When User enters password "secret_sauce"
    When User clicks on the login button

  Scenario: Open SauceDemo login page
    Then User should be redirected to the homepage
  
  Scenario: Add products to cart
    When Add the first product to the cart
    Then The shopping cart icon must display an item
    Then The add button should be changed to remove

  Scenario: Remove products from cart
  When Add the first product to the cart
    When Remove the product from the cart
    Then The shopping cart icon should not display any item
    Then The remove button should be changed to add

  Scenario: The shopping cart opens
    When Add the first product to the cart
    When User clicks on the cart icon
    Then User should be redirected to the cart page

 
  Scenario: Verify product in cart
    When Add the first product to the cart
    When User clicks on the cart icon
    Then The product in the cart should match the added product

  Scenario: Complete the step of entering the card payment address
    When Add the first product to the cart
    When User clicks on the cart icon
    When User clicks on the checkout button
    When User enters first name "John"
    When User enters last name "Doe"
    When User enters postal code "12345"
    When User clicks on the continue button
    Then User should be redirected to the payment information page

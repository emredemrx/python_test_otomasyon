from behave import given, when, then
from pages.login_page import LoginPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


@given('User is on the login page')
def user_is_on_the_login_page(context):
    login_page = LoginPage(context.driver)
    URL = login_page.URL
    context.driver.get(URL)

@when('User enters username "{username}"')
def user_enters_valid_username_and_password(context, username):
    login_page = LoginPage(context.driver)
    login_page.enter_username(username)

@when('User enters password "{password}"')
def user_enters_valid_username_and_password(context, password):
    login_page = LoginPage(context.driver)
    login_page.enter_password(password)

@when('User clicks on the login button')
def user_clicks_on_the_login_button(context):
    login_page = LoginPage(context.driver)
    login_page.click_login_button()




@then('User should be redirected to the homepage')
def user_should_be_redirected_to_the_homepage(context):
    login_page = LoginPage(context.driver) 
    assert WebDriverWait(context.driver, 10).until(
        EC.url_contains(login_page.SAUCEDEMO_HOMEPAGE_URL)
    ), "User is not redirected to the homepage"
    
@when('Add the first product to the cart')
def add_first_product_to_cart(context):
    login_page = LoginPage(context.driver)
    login_page.click_button(login_page.INVENTORY_ITEM_FIRST_PRODUCT_ADD_BUTTON)
    
@then('The shopping cart icon must display an item')
def the_shopping_cart_icon_must_display_an_item(context):
    login_page = LoginPage(context.driver)
    assert WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located(login_page.SHOPPING_CART_BADGE)
    ), "The first item could not be added to the cart, or the number of items in the cart could not be changed."

@then('The add button should be changed to remove')
def the_add_button_should_be_changed_to_remove(context):
    login_page = LoginPage(context.driver)
    assert WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located(login_page.INVENTORY_ITEM_FIRST_PRODUCT_REMOVE_BUTTON)
    ), "The add button could not be changed to remove."

@when('Remove the product from the cart')
def remove_the_product_from_the_cart(context):
    login_page = LoginPage(context.driver)
    login_page.click_button(login_page.INVENTORY_ITEM_FIRST_PRODUCT_REMOVE_BUTTON)

@then('The shopping cart icon should not display any item')
def the_shopping_cart_icon_should_not_display_any_item(context):
    login_page = LoginPage(context.driver)
    assert WebDriverWait(context.driver, 10).until(
        EC.invisibility_of_element_located(login_page.SHOPPING_CART_BADGE)
    ), "The first item could not be removed from the cart, or the number of items in the cart could not be changed."

@then('The remove button should be changed to add')
def the_remove_button_should_be_changed_to_add(context):
    login_page = LoginPage(context.driver)
    assert WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located(login_page.INVENTORY_ITEM_FIRST_PRODUCT_ADD_BUTTON)
    ), "The remove button could not be changed to add."

@when('User clicks on the cart icon')
def user_clicks_on_the_cart_icon(context):
    login_page = LoginPage(context.driver)
    login_page.click_button(login_page.SHOPPING_CART_ICON)

@then('User should be redirected to the cart page')
def user_should_be_redirected_to_the_cart_page(context):
    login_page = LoginPage(context.driver)
    assert WebDriverWait(context.driver, 10).until(
        EC.url_contains(login_page.SHOPPING_CART_URL)
    ), "User is not redirected to the cart page."

@then('The product in the cart should match the added product')
def the_product_in_the_cart_should_match_the_added_product(context):
    login_page = LoginPage(context.driver)
    assert WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located(login_page.CART_PRODUCT_NAME)
    ), "The product in the cart does not match the added product."


@when('User clicks on the checkout button')
def user_clicks_on_the_checkout_button(context):
    login_page = LoginPage(context.driver)
    login_page.click_button(login_page.CART_CHECKOUT_BUTTON)

@when('User enters first name "{first_name}"')
def user_enters_first_name(context, first_name):
    login_page = LoginPage(context.driver)
    context.driver.find_element(*login_page.CART_FIRST_NAME_INPUT).send_keys(first_name)
@when('User enters last name "{last_name}"')
def user_enters_last_name(context, last_name):
    login_page = LoginPage(context.driver)
    context.driver.find_element(*login_page.CART_LAST_NAME_INPUT).send_keys(last_name)
@when('User enters postal code "{postal_code}"')
def user_enters_postal_code(context, postal_code):
    login_page = LoginPage(context.driver)
    context.driver.find_element(*login_page.CART_POSTAL_CODE_INPUT).send_keys(postal_code)
@when('User clicks on the continue button')
def user_clicks_on_the_continue_button(context):
    login_page = LoginPage(context.driver)
    login_page.click_button(login_page.CART_CONTINUE_BUTTON)

@then('User should be redirected to the payment information page')
def user_should_be_redirected_to_the_payment_information_page(context):
    login_page = LoginPage(context.driver)
    assert WebDriverWait(context.driver, 10).until(
        EC.url_contains(login_page.SHOPPING_CART_WITH_ADDRESS_ADDED_URL)
    ), "User is not redirected to the payment information page."
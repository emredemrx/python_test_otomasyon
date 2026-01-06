from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage): 

    URL = "https://www.saucedemo.com/"

    #Locators 
    SAUCEDEMO_HOMEPAGE_URL="https://www.saucedemo.com/inventory.html"
    USERNAME_INPUT = (By.ID,"user-name")
    user_name = "standard_user"
    password = "secret_sauce"
    PASSWORD_INPUT = (By.ID,"password")
    LOGIN_BUTTON = (By.ID,"login-button")
    PRODUCTS_TITLE = (By.XPATH,"//span[@data-test='title' and contains(text(),'Products')]")
    SHOPPING_CART_BADGE = (By.XPATH,"//span[@data-test='shopping-cart-badge' and contains(text(),'1')]")
    
    SHOPPING_CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    INVENTORY_ITEM_FIRST_PRODUCT_NAME = (By.XPATH,"(//div[@data-test='inventory-item']//div[@data-test='inventory-item-name'])[1]")
    INVENTORY_ITEM_FIRST_PRODUCT_ADD_BUTTON = (By.XPATH,"(//div[@data-test='inventory-item']//button[contains(text(),'Add to cart')])[1]")
    INVENTORY_ITEM_FIRST_PRODUCT_REMOVE_BUTTON = (By.XPATH,"(//div[@data-test='inventory-item']//button[contains(text(),'Remove')])[1]")
    INVENTORY_ITEM_FIRST_PRODUCT_PRICE = (By.XPATH,"(//div[@data-test='inventory-item-price'])[1]")
    SHOPPING_CART_URL="https://www.saucedemo.com/cart.html"
    CART_PRODUCT_NAME = (By.XPATH,"//div[@data-test='inventory-item-name']")
    CART_PRODUCT_PRICE = (By.XPATH,"//div[@data-test='inventory-item-price']")
    CART_PRODUCT_REMOVE_BUTTON = (By.XPATH,"//button[contains(text(),'Remove')]")
    CART_CHECKOUT_BUTTON = (By.ID,"checkout")
    CART_CONTINUE_SHOPPING_BUTTON = (By.ID,"continue-shopping")
    CART_FIRST_NAME_INPUT = (By.ID,"first-name")
    CART_LAST_NAME_INPUT = (By.ID,"last-name")
    CART_POSTAL_CODE_INPUT = (By.ID,"postal-code")
    CART_CONTINUE_BUTTON = (By.ID,"continue")
    CART_CANCEL_BUTTON = (By.ID,"cancel")
    CART_FINISH_BUTTON = (By.ID,"finish")
    ADD_ADDRESS_URL= "https://www.saucedemo.com/checkout-step-two.html"
    SHOPPING_CART_WITH_ADDRESS_ADDED_URL = "https://www.saucedemo.com/checkout-step-two.html"
    ORDER_CREDIT_CARD_TITLE = (By.XPATH,"//div[@data-test='payment-info-label']")
    ORDER_SHIPPING_TITLE = (By.XPATH,"//div[@data-test='shipping-info-label']") 
    ORDER_PRICE_TITLE = (By.XPATH,"//div[@data-test='total-info-label']")
    ORDER_TOTAL_PRICE = (By.XPATH,"//div[@data-test='total-price']")
    ORDER_FINISH_BUTTON = (By.ID,"finish")
    ORDER_CANCEL_BUTTON = (By.ID,"cancel")
    ORDER_SUCCESS_URL = "https://www.saucedemo.com/checkout-complete.html"
    ORDER_SUCCESS_TITLE = (By.XPATH,"//h2[@data-test='complete-header' and contains(text(),'Thank you for your order!')]")
    ORDER_SUCCESS_DESCRIPTION = (By.XPATH,"//div[@data-test='complete-text' and contains(text(),'Your order has been dispatched, and will arrive just as fast as the pony can get there!')]")
    ORDER_SUCCESS_PONY_IMAGE = (By.XPATH,"//img[@alt='Pony Express']")
    ORDER_SUCCESS_BACK_HOME_BUTTON = (By.ID,"back-to-products")



    def open_login_page(self):
        self.open(self.URL)

    def enter_username(self, username: str):
        self.driver.find_element(*self.USERNAME_INPUT).send_keys(username)

    def enter_password(self, password: str):
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)

    def click_login_button(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()


    def click_button(self, locator):
        """Locator tuple alir ve tiklar (ör. LoginPage.SHOPPING_CART_ICON)."""
        self.click(locator)
    
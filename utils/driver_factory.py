from selenium import webdriver
from selenium.webdriver.chrome.options import Options

class DriverFactory:
    @staticmethod
    def get_driver(browser_name: str):
        if browser_name.lower() == "chrome":
            options = Options()
            # Disable Chrome password manager / save password prompt
            prefs = {
                "credentials_enable_service": False,
                "profile.password_manager_enabled": False
            }
            options.add_experimental_option("prefs", prefs)
            # Reduce automation detection and infobars
            options.add_experimental_option("excludeSwitches", ["enable-automation"])
            options.add_experimental_option('useAutomationExtension', False)
            options.add_argument("--incognito")
            options.add_argument("--disable-save-password-bubble")
            # options.add_argument("--headless")  # Run Chrome in headless mode
            driver = webdriver.Chrome(options=options)
            driver.implicitly_wait(5)
            return driver
        else:
            raise ValueError(f"Unsupported browser: {browser_name}")
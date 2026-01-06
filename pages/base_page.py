# Selenium'den farklı lokasyon stratejileri için gerekli sabitleri alıyoruz
from selenium.webdriver.common.by import By
# Element beklemek için WebDriverWait sınıfını alıyoruz
from selenium.webdriver.support.ui import WebDriverWait
# Element durum kontrolleri (tıklanabilir vs.) için bekleme koşullarını alıyoruz
from selenium.webdriver.support import expected_conditions as EC
# Zaman aşımı yakalamaları için gereken exception sınıfını alıyoruz
from selenium.common.exceptions import TimeoutException


# Tüm sayfa sınıflarının miras alacağı temel sayfa sınıfı
class BasePage:

    # Sürücü (driver) örneğini alıp saklıyoruz
    def __init__(self, driver):
        # self.driver: test sırasında kullanılacak WebDriver örneği
        self.driver = driver

    # Bir URL'i açmak için yardımcı metot
    def open(self, url):
        # driver.get ile belirtilen URL'e gider
        self.driver.get(url)

    def click(self, locator, timeout: int = 10):
        """Sadece locator tuple kabul eder: (By.SOMETHING, 'value').
        Örnek: self.click((By.ID, 'login-button'))
            """
        # Elementin tıklanabilir olmasını bekle ve tıkla
        WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator)).click()
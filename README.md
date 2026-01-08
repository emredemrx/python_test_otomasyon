# 🧪 Python Selenium Test Otomasyon Projesi

SauceDemo web sitesi için Selenium ve Behave (BDD) kullanarak geliştirilmiş otomatik test projesi.

## 📋 Proje Hakkında

Bu proje, [SauceDemo](https://www.saucedemo.com/) e-ticaret demo sitesinin temel işlevlerini test etmek için oluşturulmuştur. Page Object Model (POM) tasarım deseni kullanılarak yazılmıştır.

### Test Edilen Özellikler

- ✅ Kullanıcı girişi (Login)
- ✅ Sepete ürün ekleme
- ✅ Sepetten ürün çıkarma
- ✅ Sepet sayfasına gitme
- ✅ Sepetteki ürünleri doğrulama
- ✅ Ödeme adres bilgilerini girme

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Açıklama |
|-----------|----------|
| **Python 3.x** | Ana programlama dili |
| **Selenium** | Web otomasyon kütüphanesi |
| **Behave** | BDD (Behavior Driven Development) framework |
| **Chrome WebDriver** | Tarayıcı sürücüsü |

## 📁 Proje Yapısı

```
python_test_otomasyon/
├── features/
│   ├── login.feature          # Gherkin test senaryoları
│   ├── environment.py         # Behave hooks (before/after scenario)
│   └── steps/
│       └── login_steps.py     # Step definitions
├── pages/
│   ├── base_page.py           # Temel sayfa sınıfı
│   └── login_page.py          # Login sayfası locators ve metodlar
├── utils/
│   ├── driver_factory.py      # WebDriver oluşturma
│   ├── config_reader.py       # Konfigürasyon okuma
│   └── logger.py              # Log işlemleri
├── reports/                   # Test raporları
├── requirements.txt           # Python bağımlılıkları
└── README.md
```

## 🚀 Kurulum

### 1. Projeyi klonlayın

```bash
git clone https://github.com/emredemrx/python_test_otomasyon.git
cd python_test_otomasyon
```

### 2. Sanal ortam oluşturun

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Bağımlılıkları yükleyin

```bash
pip install selenium behave allure-behave
```

### 4. Chrome WebDriver

Chrome tarayıcınızın güncel olduğundan emin olun. Selenium 4+ ile birlikte WebDriver otomatik indirilir.

## ▶️ Testleri Çalıştırma

### Tüm testleri çalıştır

```bash
behave
```

### Belirli bir feature dosyasını çalıştır

```bash
behave features/login.feature
```

### Belirli bir senaryoyu çalıştır

```bash
behave --name "Add products to cart"
```

### Allure raporu ile çalıştır

```bash
behave -f allure_behave.formatter:AllureFormatter -o reports/allure-results
allure serve reports/allure-results
```

## 📝 Test Senaryoları

### Login & Cart Tests

| Senaryo | Açıklama |
|---------|----------|
| Open SauceDemo login page | Giriş yapıp ana sayfaya yönlendirilme |
| Add products to cart | Sepete ürün ekleme ve badge kontrolü |
| Remove products from cart | Sepetten ürün çıkarma |
| The shopping cart opens | Sepet sayfasına gitme |
| Verify product in cart | Sepetteki ürün bilgisi doğrulama |
| Complete checkout | Ödeme adres bilgilerini doldurma |

## 🔑 Test Kullanıcıları

SauceDemo sitesinde kullanılabilecek test kullanıcıları:

| Kullanıcı Adı | Şifre | Açıklama |
|---------------|-------|----------|
| `standard_user` | `secret_sauce` | Normal kullanıcı |
| `locked_out_user` | `secret_sauce` | Kilitli kullanıcı |
| `problem_user` | `secret_sauce` | Hatalı davranış gösteren kullanıcı |
| `performance_glitch_user` | `secret_sauce` | Yavaş yüklenen kullanıcı |

## 📊 Raporlama

Test sonuçları `reports/allure-results` klasöründe saklanır. Allure raporu görüntülemek için:

```bash
allure serve reports/allure-results
```

## 🤝 Katkıda Bulunma

1. Bu repo'yu fork edin
2. Yeni bir branch oluşturun (`git checkout -b feature/yeni-ozellik`)
3. Değişikliklerinizi commit edin (`git commit -m 'Yeni özellik eklendi'`)
4. Branch'inizi push edin (`git push origin feature/yeni-ozellik`)
5. Pull Request açın

## 📄 Lisans

Bu proje eğitim amaçlı oluşturulmuştur.

---

⭐ Bu projeyi beğendiyseniz yıldız vermeyi unutmayın!

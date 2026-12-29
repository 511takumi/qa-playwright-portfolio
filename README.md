# 🧪 Playwright + Pytest QA Automation Framework

Автоматизированный фреймворк для сквозного (E2E) тестирования веб-интерфейса (**UI**) и проверки **REST API** на базе **Python**, **Playwright** и **Pytest** с автоматической генерацией отчётов в **Allure** через **GitHub Actions**.

📊 **Живой интерактивный отчёт последнего прогона:**  
👉 **[Открыть Allure Dashboard (GitHub Pages)](https://github.io)**

---

## 🛠 Технологический стек
* **Язык:** Python 3.12+
* **Автоматизация браузера и API:** Playwright (Sync API & `APIRequestContext`)
* **Тест-раннер:** Pytest (фикстуры, параметризация `@pytest.mark.parametrize`, хуки)
* **Архитектурный паттерн:** Page Object Model (POM)
* **Отчётность:** Allure Framework (группировка по фичам, автоскриншоты при падении UI-тестов)
* **CI/CD:** GitHub Actions + автоматический деплой отчёта на GitHub Pages

---

## 📂 Структура проекта
```text
├── .github/workflows/
│   └── tests.yml           # CI/CD пайплайн: запуск тестов и публикация Allure-отчёта
├── pages/
│   ├── __init__.py
│   └── shop_pages.py       # Page Object классы (LoginPage, InventoryPage, CartPage, CheckoutPage)
├── test/
│   ├── __init__.py
│   ├── test_shop.py        # 9 UI-тестов (E2E покупка, негативный логин, сортировка цен, корзина, state.json)
│   └── test_api_shop.py    # 10 API-тестов (CRUD: GET, POST, PUT, DELETE, 404, параметризация, Bearer Headers)
├── conftest.py             # Фикстуры браузера/API и хук автоскриншотов при падении тестов
├── requirements.txt        # Зависимости проекта
└── README.md               # Документация проекта
```

---

## ✅ Покрытие тестами (19 автотестов)

### 🖥 UI-тесты (`test/test_shop.py` — SauceDemo)
* **Сквозной E2E-сценарий покупки:** авторизация, добавление товара в корзину и полное оформление заказа.
* **Негативные проверки авторизации (Parametrize):** заблокированный пользователь, неверный пароль, пустые поля.
* **Управление сессией (`storage_state`):** сохранение состояния авторизации в `state.json` для ускорения прогона.
* **Каталог и корзина:** добавление нескольких товаров и проверка счётчика корзины.
* **Сортировка товаров:** проверка корректности сортировки цен по возрастанию (*Low to High*).

### 🌐 API-тесты (`test/test_api_shop.py` — JSONPlaceholder REST API)
* **Полный цикл CRUD:** `GET` (получение записи и фильтрация по `userId`), `POST` (создание), `PUT` (обновление), `DELETE` (удаление).
* **Негативное тестирование:** проверка кода `404 Not Found` при запросе несуществующего ресурса.
* **Параметризация:** массовая проверка постов для списка пользователей (`user_id = 1, 2, 3`).
* **Работа с заголовками:** отправка запросов с кастомным `Authorization: Bearer` токеном и проверка `Content-Type`.

---

## 🚀 Локальный запуск

1. **Клонировать репозиторий:**
   ```bash
   git clone https://github.com
   cd qa-playwright-portfolio
   ```

2. **Установить зависимости и браузер Chromium:**
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

3. **Запустить все тесты с генерацией результатов для Allure:**
   ```bash
   pytest -v --alluredir=allure-results
   ```

4. **Сформировать и открыть отчёт локально (при наличии Allure CLI):**
   ```bash
   allure serve allure-results
   
   py -c "p='README.md'; t=open(p,encoding='utf-8').read(); t=t.replace('https://github.io', 'https://'+'511takumi.github.io/qa-playwright-portfolio/'); t=t.replace('git clone https://github.com', 'git clone https://'+'https://github.com'); open(p,'w',encoding='utf-8').write(t)"

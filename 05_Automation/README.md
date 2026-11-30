# Автоматизация UI-тестов (Python + Pytest + Playwright)

## Структура

```
05_Automation/
├── config.py              # Базовый URL и тестовые пользователи
├── conftest.py            # Фикстуры: browser, page, login_page, logged_in_page
├── pytest.ini             # Настройки и кастомные маркеры
├── requirements.txt       # Зависимости
├── pages/                 # Page Object Model
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
└── tests/
    ├── test_login.py      # Позитив/негатив, матрица валидации, logout
    ├── test_inventory.py  # Отображение, сортировка, корзина-бейдж
    ├── test_cart.py       # Состав корзины, удаление, навигация
    └── test_checkout.py   # Happy path, обязательные поля, расчёты
```

## Установка и запуск

```bash
# 1. Виртуальное окружение
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# 2. Зависимости
pip install -r requirements.txt

# 3. Браузер Playwright (один раз)
playwright install chromium

# 4. Все тесты
pytest

# 5. Только smoke
pytest -m smoke

# 6. Конкретный файл / тест
pytest tests/test_login.py -k "valid"

# 7. Параллельно (если установлен pytest-xdist)
pytest -n auto
```

## Маркеры

| Маркер | Назначение |
| :--- | :--- |
| `smoke` | Критический путь: логин → каталог → корзина → заказ |
| `regression` | Регрессионные проверки |
| `negative` | Негативные сценарии и валидации |
| `calculation` | Проверки сумм и налогов |
| `ui` | Вёрстка и навигация |

Пример запуска только негативных сценариев: `pytest -m negative`.

## Что демонстрирует код

- **Page Object Model** — локаторы и действия вынесены в `pages/`, тесты читаемы.
- **Фикстуры Pytest** — браузер на сессию, изолированный контекст на тест.
- **Явные ожидания** (`expect`) вместо `sleep` — стабильность тестов.
- **Параметризация** (`@pytest.mark.parametrize`) — матрица валидации без дублирования кода.
- **`data-test` атрибуты** — устойчивые локаторы вместо хрупких CSS-селекторов.
- **Проверки расчётов** — `pytest.approx` для денежных значений.

## Пример результата

```
tests/test_login.py::test_login_with_valid_credentials PASSED
tests/test_login.py::test_login_with_invalid_password PASSED
tests/test_login.py::test_login_locked_out_user PASSED
tests/test_inventory.py::test_sort_by_price_low_to_high PASSED
tests/test_checkout.py::test_total_calculation PASSED
...
26 passed in 42.7s
```

## CI/CD

Автотесты запускаются в GitHub Actions при изменениях в папке `05_Automation`
и вручную (`workflow_dispatch`): см. `.github/workflows/automation-ci.yml` в корне репозитория.

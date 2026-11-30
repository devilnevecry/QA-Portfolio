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

- **Page Object Model** — локаторы и действия вынесены в `pages/`, тесты читаемы. Выбрал его осознанно: когда верстка поменялась, правил только один файл.
- **Фикстуры Pytest** — браузер на сессию, изолированный контекст на тест. Браузер на сессию ускоряет прогон, контекст на тест не даёт тестам делиться cookie и корзиной.
- **Явные ожидания** (`expect`) вместо `sleep` — стабильность тестов.
- **Параметризация** (`@pytest.mark.parametrize`) — матрица валидации без дублирования кода.
- **Устойчивые локаторы** — там, где есть `data-test`, беру его; где нет, использую семантический селектор (см. разбор ниже).
- **Проверки расчётов** — `pytest.approx` для денежных значений.

## Что не сработало сразу и как я починил

Первый реальный прогон дал **4 failed / 22 passed**. Лог сохранён в `artifacts/pytest-first-run.log`,
итоговый — в `artifacts/pytest-run.log` (26 passed).

| Проблема | Причина | Что сделал |
| :--- | :--- | :--- |
| 3 теста сортировки падали с таймаутом 30 с | Ждал `[data-test="product_sort_container"]`, а у селектора на сайте нет этого атрибута | Перешёл на `select.product_sort_container` |
| Тест карточки товара видел 6 элементов вместо одного | На странице товара скрытые карточки каталога остаются в DOM с тем же `data-test` | Взял `.inventory_details_name` из контейнера деталей |
| Иногда assertion срабатывал на старой странице | SPA меняет URL асинхронно после клика | Добавил `wait_for_url("**/inventory-item.html?id=*")` |

Вывод для себя: `data-test` — это хорошо, но нельзя считать, что он есть у всех элементов.
Я теперь сначала смотрю реальный DOM через DevTools, а потом пишу локатор.

## Пример результата

```
collected 26 items
tests/test_cart.py::test_cart_holds_added_items PASSED
tests/test_checkout.py::test_total_calculation PASSED
tests/test_inventory.py::test_sort_by_price_low_to_high PASSED
tests/test_login.py::test_login_validation_matrix[case-sensitive-password] PASSED
...
26 passed in 22.50s
```

## CI/CD

Автотесты запускаются в GitHub Actions при изменениях в папке `05_Automation`
и вручную (`workflow_dispatch`): см. `.github/workflows/automation-ci.yml` в корне репозитория.

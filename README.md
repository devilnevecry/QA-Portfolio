# QA Portfolio — Middle Level

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?logo=pytest&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?logo=playwright&logoColor=white)
![Postman](https://img.shields.io/badge/Postman-FF6C37?logo=postman&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?logo=mysql&logoColor=white)
![Kibana](https://img.shields.io/badge/Kibana-005571?logo=kibana&logoColor=white)
![Jira](https://img.shields.io/badge/Jira-0052CC?logo=jira&logoColor=white)
![Locust](https://img.shields.io/badge/Locust-22A3A5?logo=locust&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)

> Практические примеры моей работы как QA Engineer: тест-дизайн и документация,
> баг-репорты, API-тестирование, SQL, автоматизация UI, анализ логов и нагрузочное тестирование.
> Уровень — **Middle**: не только «проверил вручную», но и спроектировал, автоматизировал и проанализировал.

---

## 👤 Обо мне

**QA Engineer (Middle)** — devilnevecry

- **Профиль:** [github.com/devilnevecry](https://github.com/devilnevecry)
- **Контакт:** devilnevecry@users.noreply.github.com
- **Фокус:** функциональное и API-тестирование, автоматизация на Python, проверка данных в БД, расследование инцидентов по логам.
- **Инструменты:** Jira, Postman / Newman, Playwright, Pytest, MySQL / PostgreSQL, Kibana (KQL), Locust, Git / GitHub Actions.
- **Методология:** тест-дизайн (классы эквивалентности, граничные значения, pairwise, таблицы решений), Agile / Scrum.

---

## 🛠 Feature Coverage (что я умею)

| Навык | Инструменты | Где посмотреть |
| :--- | :--- | :--- |
| **Тест-дизайн и документация** | Чек-листы, тест-кейсы, тест-план, BVA, pairwise | [01_Test_Documentation](./01_Test_Documentation) |
| **Баг-трекинг** | Jira-стиль, Severity/Priority, шаги воспроизведения | [02_Bug_Reports](./02_Bug_Reports) |
| **API-тестирование** | Postman, Newman, REST, JS-ассерты | [03_API_Testing](./03_API_Testing) |
| **Работа с БД** | SQL: JOIN, GROUP BY/HAVING, подзапросы, CTE, window functions | [04_SQL](./04_SQL) |
| **Автоматизация UI** | Python, Pytest, Playwright, Page Object Model | [05_Automation](./05_Automation) |
| **Анализ логов** | Kibana, KQL, корреляция по `trace.id`, разбор инцидента | [06_Logs_Analysis](./06_Logs_Analysis) |
| **Нагрузочное тестирование** | Locust, NFR, p95/p99, RPS | [07_Performance_Testing](./07_Performance_Testing) |
| **CI/CD** | GitHub Actions | [.github/workflows](./.github/workflows) |

---

## 📂 Структура репозитория

```text
QA-Portfolio/
├── 01_Test_Documentation/
│   ├── Checklist.md                 # Smoke, UI, авторизация, граничные значения (60+ проверок)
│   ├── Test_Cases.md                # 14 детальных тест-кейсов + матрица покрытия требований
│   ├── Test_Plan.md                 # Цели, стратегия, окружение, Entry/Exit criteria, риски
│   └── Test_Design_Techniques.md    # 7 техник тест-дизайна с примерами
├── 02_Bug_Reports/
│   ├── Bug_Reports.md               # 9 багов в стиле Jira + матрица Severity × Priority
│   └── Bug_Report_Template.md       # Переиспользуемый шаблон баг-репорта
├── 03_API_Testing/
│   ├── Demo_API.postman_collection.json  # 15 запросов, 40+ ассертов, переменные и pre-request скрипты
│   ├── Demo_API.postman_environment.json # Окружение для импорта
│   ├── API_Test_Cases.md                 # 16 API-тест-кейсов
│   └── README.md                         # Импорт в Postman и запуск через Newman
├── 04_SQL/
│   ├── schema.sql                   # 7 таблиц + тестовые данные с намеренными аномалиями
│   ├── Queries.sql                  # 20+ запросов: JOIN, агрегация, CTE, окна, data QA
│   └── README.md                    # Модель данных, инструкция, примеры находок
├── 05_Automation/
│   ├── config.py                    # Базовый URL, пользователи, вьюпорт
│   ├── conftest.py                  # Фикстуры браузера и залогиненной страницы
│   ├── pytest.ini                   # Маркеры и настройки
│   ├── requirements.txt
│   ├── pages/                       # Page Object Model (login, inventory, cart, checkout)
│   ├── tests/                       # 26 тестовых случаев (включая параметризацию)
│   └── README.md                    # Установка, запуск, маркеры
├── 06_Logs_Analysis/
│   ├── sample_logs.jsonl            # 27 обезличенных событий 4 microservices
│   ├── Kibana_KQL_Examples.md       # 30+ KQL-запросов и правила алертов
│   └── Log_Analysis_Report.md       # Разбор инцидента: пошагово, с гипотезой и рекомендациями
├── 07_Performance_Testing/
│   ├── locustfile.py                # 4 сценария с весами и кастомными проверками
│   ├── Performance_Test_Plan.md     # NFR, модель нагрузки, метрики, критерии
│   └── README.md                    # Запуск в UI и headless-режиме
├── .github/workflows/
│   └── automation-ci.yml            # Прогон автотестов в GitHub Actions
├── LICENSE                          # MIT
└── README.md
```

---

## 🔍 Ключевые артефакты

### Тест-дизайн
- Чек-лист из **60+ проверок** с разбивкой на Smoke, логин, каталог, корзину, чекаут, UI и граничные значения.
- **14 тест-кейсов** с приоритетами, предусловиями, шагами и ожидаемыми результатами + матрица покрытия требований.
- Тест-план с критериями входа/выхода и **7 методов тест-дизайна** с практическими примерами.

### Баг-репорты
- **9 дефектов** разной серьёзности: от расхождения сумм в корзине до отсутствующих ALT-атрибутов.
- Для каждого — окружение, шаги, фактический/ожидаемый результат, воспроизводимость, workaround и вложения.
- Матрица **Severity × Priority** и шаблон нового бага.

### API
- Коллекция Postman на 15 запросов: health check, авторизация, CRUD бронирований, негативные сценарии.
- Проверки статус-кодов, времени отклика, структуры JSON и типов полей.
- Передача `token` и `bookingId` между запросами; запуск через Newman.

### SQL
- Схема из 7 таблиц с «грязными» данными: расхождение сумм, отменённый но оплаченный заказ, активный товар с нулевым остатком.
- Запросы находят эти аномалии: `JOIN`, `LEFT JOIN + IS NULL`, `GROUP BY/HAVING`, `IN/NOT EXISTS`, `ROW_NUMBER`, `RANK`, `CTE`, `UNION ALL`.

### Автоматизация
- **26 тестовых случаев** (с учётом параметризации) на Pytest + Playwright с Page Object Model.
- Фикстуры браузера на сессию и изолированного контекста на тест; явные ожидания вместо `sleep`.
- Маркеры (`smoke`, `negative`, `calculation`, `regression`, `ui`) и CI-пайплайн.

### Логи и производительность
- 30+ KQL-запросов: поиск 5xx, медленные запросы, трейсинг по `trace.id`, всплески 401.
- Разбор инцидента: временная шкала, каскадный отказ `payments → orders → gateway`, гипотеза и 9 рекомендаций.
- Locust-сценарии с весами и headless-отчётностью; план с NFR и перцентилями.

---

## 🚀 Быстрый старт

```bash
# 1. Клонирование
git clone https://github.com/devilnevecry/QA-Portfolio.git
cd QA-Portfolio

# 2. Автотесты
cd 05_Automation
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
playwright install chromium
pytest -m smoke

# 3. API-тесты (Newman)
npm install -g newman
cd ../03_API_Testing
newman run Demo_API.postman_collection.json \
  -e Demo_API.postman_environment.json

# 4. Нагрузочное тестирование
cd ../07_Performance_Testing
pip install locust
locust -f locustfile.py --host=https://restful-booker.herokuapp.com
```

---

## 📊 Цифры портфолио

| Артефакт | Количество |
| :--- | :---: |
| Проверок в чек-листе | 60+ |
| Тест-кейсов | 14 |
| Методов тест-дизайна | 7 |
| Баг-репортов | 9 |
| Postman-запросов | 15 |
| API-тест-кейсов | 16 |
| SQL-запросов | 20+ |
| Автотестов (с учётом параметризации) | 26 |
| KQL-запросов | 30+ |
| Locust-сценариев | 4 |

---

## 📫 Контакты

- **GitHub:** [github.com/devilnevecry](https://github.com/devilnevecry)
- **Email:** devilnevecry@users.noreply.github.com

---

## 📝 Примечание

Все данные в репозитории обезличены или взяты из открытых источников:
демо-приложение [Sauce Demo](https://www.saucedemo.com), публичный API
[Restful-Booker](https://restful-booker.herokuapp.com), синтетические логи и тестовая БД.
Реальные коммерческие данные и учётные записи не используются.

**Лицензия:** [MIT](./LICENSE) — `@devilnevecry`, 2026.

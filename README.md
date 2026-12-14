# QA Portfolio

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?logo=pytest&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?logo=playwright&logoColor=white)
![Postman](https://img.shields.io/badge/Postman-FF6C37?logo=postman&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?logo=mysql&logoColor=white)
![Kibana](https://img.shields.io/badge/Kibana-005571?logo=kibana&logoColor=white)
![Jira](https://img.shields.io/badge/Jira-0052CC?logo=jira&logoColor=white)
![Locust](https://img.shields.io/badge/Locust-22A3A5?logo=locust&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)
![CI status](https://img.shields.io/github/actions/workflow/status/devilnevecry/QA-Portfolio/automation-ci.yml?label=CI)
![pre-commit status](https://img.shields.io/github/actions/workflow/status/devilnevecry/QA-Portfolio/pre-commit.yml?label=pre-commit)

> Мои рабочие примеры: тест-дизайн и документация, баг-репорты, API-тесты, SQL, автоматизация UI, анализ логов и нагрузочное тестирование.
> Спроектировал, автоматизировал и проверил всё сам — не просто «посмотрел вручную».

---

## 🧠 Подход

- **Фокус:** функциональное и API-тестирование, автоматизация на Python, проверка данных в БД, расследование инцидентов по логам.
- **Методология:** тест-дизайн (классы эквивалентности, граничные значения, pairwise, таблицы решений), Agile / Scrum.
- **Принцип:** сначала воспроизвожу баг и фиксирую его, потом пишу assertion. Все проверки в репозитории выверены реальными прогонами, а не только описаны на бумаге.
- **Привычка:** держу лог первого неудачного прогона рядом с финальным. По нему видно, что пошло не так и как исправлено.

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
| **BDD-спецификации** | Gherkin, Scenario Outline, tags | [08_BDD_Features](./08_BDD_Features) |
| **Эксплоративное тестирование** | Чартер, эвристики SFDCPOTI, time-box | [09_Exploratory_Testing](./09_Exploratory_Testing) |
| **Тестовые данные** | Python, детерминированный seed, SQL/JSON | [10_Test_Data](./10_Test_Data) |
| **Доступность** | axe-core, WCAG 2.1 A/AA, Playwright | [11_Accessibility](./11_Accessibility) |
| **Мобильное тестирование** | Device emulation, тап-сценарии, генератор профилей, Appium capabilities | [12_Mobile_Testing](./12_Mobile_Testing) |
| **Отчётность и аналитика** | Test Summary, Defect Analysis, Traceability, живой дашборд | [Reports](./Reports) |
| **Визуальные доказательства** | Реальные скрины 1920×1080 и 390×844 | [13_Evidence](./13_Evidence) |
| **CI/CD** | GitHub Actions: UI + API + SQL + a11y + mobile | [.github/workflows](./.github/workflows) |

---

## 🔁 Тестовый процесс (pipeline)

```mermaid
flowchart TD
    G["Цели и риски<br/>Test Plan · 01"] --> D["Тест-дизайн<br/>чек-лист, кейсы, BVA/pairwise · 01"]
    D --> M["Ручные проверки и баги<br/>02 · exploratory 09"]
    D --> A["Автоматизация по слоям"]
    A --> API["API: Newman · 03"]
    A --> SQL["Данные: SQL-проверки · 04"]
    A --> UI["UI: Playwright + POM · 05"]
    A --> LOG["Логи: Kibana/KQL · 06"]
    A --> PERF["Нагрузка: Locust · 07"]
    A --> BDD["BDD: Gherkin · 08"]
    A --> DATA["Тест-данные: генератор · 10"]
    A --> A11Y["Доступность: axe · 11"]
    A --> MOB["Мобильные: эмуляция · 12"]
    M --> R["Отчётность<br/>Test Summary · Defect Analysis · Traceability · Reports/"]
    API --> R
    SQL --> R
    UI --> R
    LOG --> R
    PERF --> R
    MOB --> R
    R --> PG["GitHub Pages (план)<br/>dashboard.html + evidence"]
    CI["GitHub Actions · 5 джобов<br/>push/PR по путям + weekly schedule пн 06:00 UTC"] -.-> A
    CI -.-> R
    EV["Evidence: first-run и финальные логи,<br/>скриншоты 1920×1080 / 390×844 · 13"] -.-> R
```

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
│   ├── Demo_API.postman_collection.json  # 15 запросов, 32 ассерта, переменные и pre-request скрипты
│   ├── Demo_API.postman_environment.json # Окружение для импорта
│   ├── API_Test_Cases.md                 # 17 API-тест-кейсов
│   ├── README.md                         # Импорт в Postman и запуск через Newman
│   └── artifacts/                        # newman-first-run.log (5 failed) + newman-run.log (0 failed)
├── 04_SQL/
│   ├── schema.sql                   # 7 таблиц + тестовые данные с намеренными аномалиями
│   ├── Queries.sql                  # 26 запросов: JOIN, агрегация, CTE, окна, data QA
│   ├── run_checks.py                # Адаптация схемы под SQLite и прогон всех запросов
│   ├── README.md                    # Модель данных, инструкция, примеры находок
│   └── artifacts/query-results.log  # Реальный вывод 26 запросов
├── 05_Automation/
│   ├── config.py                    # Базовый URL, пользователи, вьюпорт
│   ├── conftest.py                  # Фикстуры браузера и залогиненной страницы
│   ├── pytest.ini                   # Маркеры и настройки
│   ├── requirements.txt
│   ├── pages/                       # Page Object Model (login, inventory, cart, checkout)
│   ├── tests/                       # 26 тестовых случаев (включая параметризацию)
│   ├── README.md                    # Установка, запуск, маркеры, разбор падений
│   └── artifacts/                   # pytest-first-run.log (4 failed) + pytest-run.log (26 passed)
├── 06_Logs_Analysis/
│   ├── sample_logs.jsonl            # 27 обезличенных событий 4 microservices
│   ├── Kibana_KQL_Examples.md       # 30+ KQL-запросов и правила алертов
│   └── Log_Analysis_Report.md       # Разбор инцидента: пошагово, с гипотезой и рекомендациями
├── 07_Performance_Testing/
│   ├── locustfile.py                # 4 сценария с весами и кастомными проверками
│   ├── Performance_Test_Plan.md     # NFR, модель нагрузки, метрики, критерии
│   ├── README.md                    # Запуск в UI и headless-режиме
│   └── artifacts/                   # locust-run.log, HTML-отчёт, stats.csv
├── 08_BDD_Features/
│   ├── login.feature                # Вход, валидации, logout
│   ├── cart.feature                 # Корзина и навигация
│   ├── checkout.feature             # Оформление, расчёты, известный баг
│   └── README.md                    # Связь сценариев с автотестами
├── 09_Exploratory_Testing/
│   ├── Session_Charter.md           # Цель, область, эвристики, таймбокс
│   ├── Session_Notes.md             # Хронология и находки реальной сессии
│   └── README.md
├── 10_Test_Data/
│   ├── generate_data.py             # Детерминированный генератор (seed=42)
│   ├── README.md
│   └── artifacts/                   # generated-data.json + generated-inserts.sql
├── 11_Accessibility/
│   ├── axe_check.py                 # axe-core 4.10.2 через Playwright
│   ├── README.md
│   └── artifacts/axe-results.json   # 0 violations на 2 страницах
├── 12_Mobile_Testing/
│   ├── generate_mobile_data.py      # 5 профилей, 5 сетей, 4 локали, телефоны
│   ├── Mobile_Checklist.md          # Вёрстка, тач, сценарии, сеть
│   ├── Mobile_Test_Plan.md          # Эмуляция vs реальные устройства, метрики
│   ├── Appium_Capabilities.md       # Конфиги для реальных iOS/Android
│   ├── conftest.py / test_mobile.py # 8 тестов × 4 профиля (tap, landscape, checkout)
│   ├── README.md
│   └── artifacts/                   # mobile-test-data.json, два лога прогонов
├── 13_Evidence/
│   ├── capture_evidence.py          # Съёмка реальных скринов 1920×1080 + 390×844
│   ├── README.md
│   └── artifacts/                   # 9 PNG + capture-manifest.json
├── Reports/
│   ├── Test_Summary_Report.md       # Итоги прогонов, метрики, Go с условиями
│   ├── Defect_Analysis.md           # Распределение дефектов и приоритизация
│   ├── Traceability_Matrix.md       # Требования ↔ тесты ↔ баги ↔ автотесты ↔ SQL
│   ├── Working_Process.md           # Требования, команда, жизненный цикл бага
│   ├── generate_dashboard.py        # Сбор метрик из логов
│   ├── dashboard.html               # Живой дашборд с галереей скриншотов
│   └── dashboard-data.json          # Машиночитаемые метрики
├── .github/workflows/
│   └── automation-ci.yml            # 5 джобов: UI, API, SQL, accessibility, mobile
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
- **10 зарегистрированных находок**: 6 открытых (1 Major, 5 Minor) и 4 закрытые как **Not a Bug**: сумма в корзине, валидация логина, ALT-атрибуты и перекрытие на 390 px. Все четыре гипотезы опровергнуты замерами и скриншотами.
- Для каждого — окружение, шаги, фактический/ожидаемый результат, воспроизводимость и workaround.
- Матрица **Severity × Priority**, аналитика дефектов и шаблон нового бага.

### API
- Коллекция Postman на 15 запросов: health check, авторизация, CRUD бронирований, негативные сценарии.
- Проверки статус-кодов, времени отклика, структуры JSON и типов полей.
- Передача `token`, `bookingId` и `filteredBookingId` между запросами; запуск через Newman.
- В коллекции отражены **реальные расхождения с документацией**: `POST /auth` возвращает 200 при неверном пароле, список выдаёт только ID, `additionalneeds` необязателен.

### SQL
- Схема из 7 таблиц с «грязными» данными: расхождение сумм, отменённый но оплаченный заказ, активный товар с нулевым остатком.
- **26 запросов** находят эти аномалии: `JOIN`, `LEFT JOIN + IS NULL`, `GROUP BY/HAVING`, `IN/NOT EXISTS`, `ROW_NUMBER`, `RANK`, `CTE`, `UNION ALL`.
- `run_checks.py` прогоняет их локально на SQLite и пишет реальный вывод в `artifacts/query-results.log`.

### Автоматизация
- **26 тестовых случаев** (с учётом параметризации) на Pytest + Playwright с Page Object Model.
- Фикстуры браузера на сессию и изолированного контекста на тест; явные ожидания вместо `sleep`.
- Маркеры (`smoke`, `negative`, `calculation`, `regression`, `ui`) и CI-пайплайн.
- Первый прогон дал 4 падения; все причины и исправления описаны в `05_Automation/README.md`.

### Логи и производительность
- 30+ KQL-запросов: поиск 5xx, медленные запросы, трейсинг по `trace.id`, всплески 401.
- Разбор инцидента: временная шкала, каскадный отказ `payments → orders → gateway`, гипотеза и 9 рекомендаций.
- Locust: реальный прогон 10 ВП / 30 с: 123 запроса, 0 отказов, p95 500 мс, 4.23 req/s; HTML-отчёт в `artifacts/`.

### BDD, эксплоратив и данные
- 3 Gherkin-фичи (`login`, `cart`, `checkout`) с `Scenario Outline` и тегом `@known-bug`, связанные с автотестами.
- Эксплоративная сессия по чартеру: эвристики SFDCPOTI, хронология находок, рефлексия и обновление чек-листа.
- Генератор тестовых данных на stdlib с фиксированным seed: JSON для API и INSERT'ы для БД.

### Доступность, мобильные и отчётность
- axe-core 4.10.2: реальный аудит двух страниц, 0 violations; ложная находка BUG-009 закрыта как Not a Bug.
- Мобильные: 5 профилей устройств, 4 реально прогонялись; тап-сценарии, смена ориентации, полный чекаут на мобиле.
- Найден **BUG-010** (тач-цели 20 / 34 / 41 px вместо 44), а подозрение на перекрытие (**BUG-007**) опровергнуто замерами и закрыто как Not a Bug.
- 12 xfail в мобильных тестах. Это не «скрытые падения»: у каждого указан BUG-010, и после исправления pytest даст XPASS.
- **9 настоящих скриншотов** в 1920×1080 и 390×844: логин, каталог, корзина, обзор заказа с корректным итогом $10.79, принятый индекс `abc`, замер тач-цели 20×20 px.
- `Reports/dashboard.html` сам собирает метрики из логов и показывает галерею доказательств.
- `Reports/Test_Summary_Report.md` — метрики прогонов и вердикт **Go с условиями** с обоснованием.
- `Reports/Defect_Analysis.md` — распределение дефектов, приоритизация исправлений.
- `Reports/Traceability_Matrix.md` — требования ↔ тест-кейсы ↔ баги ↔ автотесты ↔ API ↔ SQL, плюс 5 честно описанных пробелов покрытия.
- `Reports/Working_Process.md` — как я работаю с требованиями, разработчиком и дефектами.
- `Reports/dashboard.html` — живой дашборд, который сам считает метрики из логов (`generate_dashboard.py`).

### Реальные прогоны

| Артефакт | Первый запуск | Итог |
| :--- | :--- | :--- |
| Pytest | `pytest-first-run.log` — 4 failed, 22 passed | `pytest-run.log` — 26 passed |
| Newman | `newman-first-run.log` — 5 failed, 31 assertion | `newman-run.log` — 0 failed, 32 assertion |
| SQL | — | `query-results.log` — 26 запросов без ошибок |
| Locust | — | 123 запроса, 0 отказов, p95 500 мс |
| axe-core | — | 0 violations на 2 страницах |
| Генератор данных | — | 10 клиентов, 10 товаров, 5 броней |
| Мобильные тесты | `mobile-first-run.log` — 4 failed, 20 passed | `mobile-run.log` — 20 passed, 12 xfailed |
| Генератор мобильных данных | — | 5 профилей, 5 сетей, 4 локали |

Оба первых лога оставлены намеренно. По ним видно, как выглядит настоящая отладка, а не только идеальный результат.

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

# 5. SQL-проверки локально (без MySQL)
cd ../04_SQL
python run_checks.py > artifacts/query-results.log

# 6. Accessibility
cd ../11_Accessibility
python axe_check.py

# 7. Генерация тестовых данных
cd ../10_Test_Data
python generate_data.py

# 8. Мобильное тестирование
cd ../12_Mobile_Testing
python generate_mobile_data.py
python -m pytest

# 9. Скриншоты-доказательства и живой дашборд
cd ../13_Evidence
python capture_evidence.py
cd ../Reports
python generate_dashboard.py
```

---

## 🖼 Визуальные доказательства

Реальные скриншоты прогонов лежат в [13_Evidence](./13_Evidence/artifacts) вместе
с манифестом захвата (`capture-manifest.json`). Избранное:

| Каталог (desktop 1920×1080) | Чекаут после удаления товара (desktop) |
|---|---|
| ![Sauce Demo — каталог](13_Evidence/artifacts/03_catalog_1920x1080.png) | ![Sauce Demo — чекаут](13_Evidence/artifacts/05_checkout_after_remove_1920x1080.png) |

| Каталог (mobile 390×844) | Цель нажатия ниже гайдлайна WCAG (mobile) |
|---|---|
| <img src="13_Evidence/artifacts/08_mobile_catalog_390x844.png" width="300" alt="Sauce Demo — мобильный каталог"> | <img src="13_Evidence/artifacts/09_bug010_touch_target_390x844.png" width="300" alt="BUG-010 — маленькая цель нажатия"> |

Остальные кадры (login, валидация, корзина, завершение заказа, BUG-006) — в каталоге
[13_Evidence/artifacts](./13_Evidence/artifacts), назначение каждого файла описано в его README.

## 🚀 Публикация и расписание CI

- **GitHub Pages (план, пока не включено):** публиковать статику из `Reports/`
  (`dashboard.html` + `dashboard-data.json`) и галерею `13_Evidence/artifacts`
  отдельным Pages-workflow (артефакт только из этих каталогов, без секретов и исходников
  тестов). После включения ссылка на живой дашборд появится здесь.
- **Расписание CI:** `automation-ci.yml` запускается по push/PR затронутых путей
  и еженедельно по расписанию (понедельник 06:00 UTC, `schedule.cron`),
  чтобы бейджи и артефакты не протухали без изменений в коде.
- **Dependabot-ветки:** на момент документации открыто 9 веток мажорных апдейтов
  (GitHub Actions `checkout-7`, `setup-node-7`, `setup-python-7`, `upload-artifact-7`,
  `cache-6` и pip-линейки `mypy`/`playwright`/`pytest`/`ruff`) плюс служебная
  `agent/account1/portfolio-improvements`. Они не смержены намеренно: мажорные
  бампы требуют отдельного прогона соответствующего workflow перед мержем.

## 💡 Лайфхаки и советы (чтобы не наступить на те же грабли)

Вот что я вынес из своего опыта, чтобы вы могли стартовать быстрее:

**1. Сначала смотрите в DevTools, потом пишите локатор**
Не стоит угадывать, какой `data-test` или класс у элемента. Откройте DevTools, найдите элемент, посмотрите реальный DOM, и только потом пишите селектор в автотесте. Это сэкономит часы отладки таймаутов.

**2. Держите первый неудачный лог рядом с финальным**
Не удаляйте лог с ошибками после того, как починили тест. Первый лог показывает, что именно сломалось, а финальный — что починили. Это полезно и вам, и тому, кто будет читать код через полгода.

**3. Не храните пароли в коде**
Вынесите учётные данные в переменные окружения (см. `.env.example`). Даже для демо-сайта — это хорошая привычка, которая спасёт от случайной утечки в публичный репозиторий.

**4. Используйте `xfail(strict=True)` для известных багов**
Если баг известен, но не исправлен, помечайте тест как `xfail(strict=True)`. Как только разработчики починят баг, тест сам упадёт с `XPASS`, и вы поймёте, что можно снять метку. Это честнее, чем просто удалить тест или оставить его упавшим.

**5. Автоматизируйте проверку качества кода**
Подключите `ruff` и `mypy` ещё до первого коммита. Лучше пусть CI ловит опечатку в имени переменной, чем ревьюер на код-ревью. Я добавил `pre-commit` и отдельный workflow, чтобы проверка происходила автоматически.

**6. Для начала достаточно эмуляции устройств**
Не нужно сразу покупать реальные айфоны и андроиды. Playwright с эмуляцией устройств покрывает 80% мобильных сценариев. Реальные устройства через Appium подключайте только когда понадобится проверить жесты, биометрию или прерывания (звонок, уведомление).

---

## 📊 Цифры портфолио

| Артефакт | Количество |
| :--- | :---: |
| Проверок в чек-листе | 60+ |
| Тест-кейсов | 14 |
| Методов тест-дизайна | 7 |
| Баг-репортов | 10 |
| Postman-запросов | 15 |
| API-тест-кейсов | 17 |
| SQL-запросов | 26 |
| Автотестов (с учётом параметризации) | 26 |
| KQL-запросов | 30+ |
| Locust-сценариев | 4 |
| Gherkin-фич | 3 |
| Эксплоративных сессий | 1 |
| Сгенерированных записей данных | 25 |
| Страниц в axe-аудите | 2 |
| Отчётов в `Reports/` | 5 |
| Скриншотов-доказательств | 9 |
| Мобильных профилей | 5 |
| Мобильных тестовых случаев | 32 (8 × 4 профиля) |
| Джоб в GitHub Actions | 5 |
| Проверка кода pre-commit | ruff |
| Автообновление зависимостей | Dependabot (раз в неделю) |

---

## 🗂 Как читать ревьюеру

| Вопрос | Где смотреть |
| :--- | :--- |
| Тест-кейсы и покрытие | `01_Test_Documentation/Test_Cases.md`, `01_Test_Documentation/Checklist.md` |
| Баги и приоритеты | `02_Bug_Reports/Bug_Reports.md` |
| API-тесты | `03_API_Testing/Demo_API.postman_collection.json`, `03_API_Testing/API_Test_Cases.md` |
| SQL и аномалии данных | `04_SQL/Queries.sql`, `04_SQL/artifacts/query-results.log` |
| UI-автотесты | `05_Automation/tests/`, `05_Automation/artifacts/pytest-run.log` |
| Логи и инцидент | `06_Logs_Analysis/Log_Analysis_Report.md` |
| Нагрузка | `07_Performance_Testing/locustfile.py`, `07_Performance_Testing/artifacts/` |
| BDD | `08_BDD_Features/*.feature` |
| Доступность | `11_Accessibility/axe_check.py`, `11_Accessibility/artifacts/axe-results.json` |
| Мобильные | `12_Mobile_Testing/test_mobile.py`, `12_Mobile_Testing/artifacts/mobile-run.log` |
| Дашборд и метрики | `Reports/dashboard.html`, `Reports/Test_Summary_Report.md` |
| Вердикт релиза | `Reports/Test_Summary_Report.md` (Go с условиями) |
| Скриншоты-доказательства | `13_Evidence/artifacts/` |
| Автопроверка кода | `.github/workflows/pre-commit.yml` |
| Зависимости | `.github/dependabot.yml` |

Реальные логи первых и итоговых прогонов оставлены намеренно. По ним видно отладку, а не только идеальный результат.
Учётные данные не хранятся в репозитории (см. `.env.example` и раздел «Безопасность»).

## 📝 Примечание

Все данные в репозитории обезличены или взяты из открытых источников:
демо-приложение [Sauce Demo](https://www.saucedemo.com), публичный API
[Restful-Booker](https://restful-booker.herokuapp.com), синтетические логи и тестовая БД.
Реальные коммерческие данные и учётные записи не используются.

## 🔐 Безопасность

Реальные учётные данные не хранятся в репозитории. Пароль Sauce Demo и логины
вынесены в переменные окружения со значениями по умолчанию (`05_Automation/config.py`,
`11_Accessibility/axe_check.py`). Пример заполнения — в `.env.example`; файл `.env`
добавлен в `.gitignore` и не коммитится.

**Лицензия:** [MIT](./LICENSE), 2026.

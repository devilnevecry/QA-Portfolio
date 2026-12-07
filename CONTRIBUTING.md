# Руководство по участию в разработке (CONTRIBUTING)

Краткая инструкция для тех, кто хочет добавить тест, обновить артефакт прогона или
внести изменение в репозиторий QA Portfolio.

## Перед началом

1. Создайте ветку от `main`, например `feature/описание-изменения`.
2. Работайте только в своей ветке; не смешивайте чужие правки со своими.
3. Перед коммитом проверьте `git status`, чтобы не включить лишние файлы.

## Как добавить тест

- **UI (Playwright/Pytest):** `05_Automation/tests/test_*.py`, используйте Page Object Model из `05_Automation/pages/`, фикстуры из `05_Automation/conftest.py`, маркеры из `05_Automation/pytest.ini`.
- **Мобильные:** `12_Mobile_Testing/test_mobile.py`, фикстура `mobile_page` из `12_Mobile_Testing/conftest.py` (кортеж `page, profile`).
- **API (Newman):** запросы в `03_API_Testing/Demo_API.postman_collection.json`, окружение в `Demo_API.postman_environment.json`.
- **SQL:** запросы в `04_SQL/Queries.sql`, прогон через `04_SQL/run_checks.py`.
- Новый тест должен пройти реальным прогоном перед коммитом.

## Как обновить артефакт прогона

Реальные логи прогонов (`.log`) коммитится в репозиторий намеренно (см. `.gitignore`, правила отрицания `!.../*.log`).

- **UI:** `cd 05_Automation && pytest` → `artifacts/pytest-run.log`.
- **API:** `newman run ... --reporter-junit-export ...` → `artifacts/newman-run.log`.
- **SQL:** `cd 04_SQL && python run_checks.py > artifacts/query-results.log`.
- **Мобильные:** `cd 12_Mobile_Testing && python generate_mobile_data.py && python -m pytest` → `artifacts/mobile-run.log`.
- **Accessibility:** `cd 11_Accessibility && python axe_check.py` → `artifacts/axe-results.json`.
- **Дашборд:** `cd Reports && python generate_dashboard.py` → `dashboard.html` + `dashboard-data.json`.
- **Скриншоты:** `cd 13_Evidence && python capture_evidence.py` → `artifacts/*.png`.

Не перезаписывайте артефакты без реального прогона; первый и итоговый логи хранятся как доказательство отладки.

## Безопасность

Реальные секреты не хранятся в репозитории. Учётные данные Sauce Demo вынесены в `.env`
(см. `.env.example`). Не коммитьте `.env` и не добавляйте пароли в код.

## Проверка перед коммитом

```bash
# 05_Automation
cd 05_Automation
pip install -r requirements.txt
ruff check . && ruff format --check . && mypy .
pytest

# Корень
cd ..
python -m pytest tests/
```

## Committing

- Пишите осмысленные сообщения коммитов на русском языке, в стиле существующих.
- Не коммитьте `.env`, `.venv`, `__pycache__`, `.pytest_cache`, `.ruff_cache`.
- Коммит создавайте только по явной просьбе владельца репозитория.

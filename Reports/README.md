# Отчётность

| Файл | Назначение |
| :--- | :--- |
| `Test_Summary_Report.md` | Итоги прогонов, метрики, вердикт по релизу |
| `Defect_Analysis.md` | Распределение дефектов, приоритизация, наблюдения |
| `Traceability_Matrix.md` | Требования ↔ тест-кейсы ↔ баги ↔ автотесты ↔ API ↔ SQL |
| `Working_Process.md` | Как я работаю с требованиями, разработчиком и дефектами |
| `generate_dashboard.py` | Сбор метрик из реальных логов |
| `dashboard-data.json` | Машиночитаемые метрики (результат генератора) |
| `dashboard.html` | Самостоятельный HTML-дашборд с графиками и галереей скриншотов |

## Дашборд

Открыть `dashboard.html` в браузере — внешние библиотеки не нужны.
Данные берутся из логов прогонов, а не вводятся вручную:

```bash
python generate_dashboard.py
```

Генератор читает:

- `05_Automation/artifacts/pytest-run.log`
- `03_API_Testing/artifacts/newman-run.log`
- `04_SQL/artifacts/query-results.log`
- `07_Performance_Testing/artifacts/locust-results_stats.csv`
- `11_Accessibility/artifacts/axe-results.json`
- `12_Mobile_Testing/artifacts/mobile-run.log`
- `02_Bug_Reports/Bug_Reports.md`
- `13_Evidence/artifacts/*.png`

После любого нового прогона достаточно перезапустить генератор — цифры обновятся сами.

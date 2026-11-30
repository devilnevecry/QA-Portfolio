# Нагрузочное тестирование (Locust)

## Файлы

| Файл | Назначение |
| :--- | :--- |
| `locustfile.py` | Сценарии нагрузки для Restful-Booker API |
| `Performance_Test_Plan.md` | План: цели, NFR, модели нагрузки, метрики |

## Установка

```bash
pip install locust
```

## Запуск

### С веб-интерфейсом

```bash
locust -f locustfile.py --host=https://restful-booker.herokuapp.com
```

Открыть http://localhost:8089, указать количество пользователей и скорость наращивания.

### В headless-режиме (для CI / отчёта)

```bash
locust -f locustfile.py \
  --host=https://restful-booker.herokuapp.com \
  --headless \
  --users 50 \
  --spawn-rate 5 \
  --run-time 2m \
  --html report.html \
  --csv results
```

## Сценарии

| Метод / Endpoint | Вес | Проверка |
| :--- | :---: | :--- |
| GET /booking | 3 | Статус 200, ответ — массив |
| GET /booking/1 | 2 | Статус 200 или 404 |
| POST /booking | 1 | Статус 200, есть `bookingid` и `booking` |
| GET /ping | 1 | Доступность сервиса |

## Реальный прогон

Выполнен headless-запуск: 10 ВП, скорость 2 ВП/с, длительность 30 с.
Лог — `artifacts/locust-run.log`, HTML-отчёт — `artifacts/locust-report.html`,
статистика — `artifacts/locust-results_stats.csv`.

| Сценарий | Запросов | Avg | p95* | Max | Отказов |
| :--- | :---: | :---: | :---: | :---: | :---: |
| GET /booking | 63 | 343 мс | 330 мс | 667 мс | 0 |
| POST /booking | 19 | 182 мс | 490 мс | 492 мс | 0 |
| GET /booking/1 | 26 | 216 мс | 500 мс | 507 мс | 0 |
| GET /ping | 15 | 216 мс | 600 мс | 601 мс | 0 |
| **Итого** | **123** | **276 мс** | **500 мс** | **667 мс** | **0 (0%)** |

\* p95 в Locust приблизительный (округление по корзинам), поэтому в единичных строках он может отличаться от Max.

Пропускная способность — 4.23 req/s. Все NFR из плана соблюдены:
p95 GET /booking = 330 мс (< 1000 мс), p95 POST /booking = 490 мс (< 1500 мс), отказов 0%.

> Небольшая нагрузка выбрана сознательно: это публичный демо-сервер, который используют другие люди.
> Для настоящего стресс-теста (50–100 ВП) нужен собственный экземпляр API.

## Какие навыки продемонстрированы

- Моделирование нагрузки (`HttpUser`, `task`, `wait_time`).
- Веса сценариев и реалистичный think time.
- Кастомные проверки ответа через `catch_response=True` / `response.failure()`.
- Проверка структуры JSON под нагрузкой, а не только статус-кода.
- Понимание метрик: avg, p95/p99, RPS, failure rate, concurrency.
- Headless-запуск и генерация HTML/CSV-отчётов.

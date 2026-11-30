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

## Какие навыки продемонстрированы

- Моделирование нагрузки (`HttpUser`, `task`, `wait_time`).
- Веса сценариев и реалистичный think time.
- Кастомные проверки ответа через `catch_response=True` / `response.failure()`.
- Проверка структуры JSON под нагрузкой, а не только статус-кода.
- Понимание метрик: avg, p95/p99, RPS, failure rate, concurrency.
- Headless-запуск и генерация HTML/CSV-отчётов.

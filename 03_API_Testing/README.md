# API-тестирование — инструкция

## Что здесь лежит

| Файл | Назначение |
| :--- | :--- |
| `Demo_API.postman_collection.json` | Коллекция запросов с JS-ассертами и переменными |
| `Demo_API.postman_environment.json` | Окружение с базовым URL и переменными |
| `API_Test_Cases.md` | Описание тест-кейсов и результатов |

Объект тестирования: **Restful-Booker API** — https://restful-booker.herokuapp.com

## Как импортировать в Postman

1. Открыть Postman → **Import** → **Upload Files**.
2. Выбрать оба JSON-файла из этой папки.
3. В правом верхнем углу выбрать окружение **Restful-Booker QA**.
4. Открыть коллекцию **Restful-Booker API — QA Portfolio**.

## Порядок запуска

Запросы сгруппированы в 4 папки, и их следует запускать по порядку:

1. **01. Health & Auth** — `GET /ping`, `POST /auth` (сохраняет `token`).
2. **02. Bookings — Read** — получение списка и конкретного бронирования (сохраняет `bookingId`).
3. **03. Bookings — Create** — создание бронирования (обновляет `bookingId`).
4. **04. Bookings — Update & Delete** — PUT / PATCH / DELETE и проверка удаления.

> Важно: `POST /auth` должен выполняться перед PUT/PATCH/DELETE — он наполняет переменную `token`.

## Запуск из терминала (Newman)

```bash
# Установка Newman
npm install -g newman

# Запуск коллекции с окружением
newman run Demo_API.postman_collection.json \
  -e Demo_API.postman_environment.json \
  --reporters cli,json \
  --reporter-json-export results.json

# С ограничением времени и выводом отчёта
newman run Demo_API.postman_collection.json \
  -e Demo_API.postman_environment.json \
  --delay-request 200 \
  --timeout-script 5000
```

## Реальный прогон Newman

Первый запуск: **31 assertion, 5 failed**. Второй (после правок): **32 assertions, 0 failed**.
Логи обоих прогонов: `artifacts/newman-first-run.log` и `artifacts/newman-run.log`.

```
┌─────────────────────────┬────────────────────┬────────────────────┐
│                         │            executed │             failed │
├─────────────────────────┼────────────────────┼────────────────────┤
│              iterations │                  1 │                  0 │
│                requests │                 15 │                  0 │
│            test-scripts │                 15 │                  0 │
│      prerequest-scripts │                  3 │                  0 │
│              assertions │                 32 │                  0 │
└─────────────────────────┴────────────────────┴────────────────────┘
average response time: 206ms [min: 167ms, max: 575ms]
```

## Расхождения с ожидаемым контрактом (найдено в первом прогоне)

| Ожидал | Факт | Как обработал |
| :--- | :--- | :--- |
| `/ping` < 500 мс | 510 мс — первый запрос после «холодного» старта | Порог 1000 мс; 500 мс оставил как «целевой», а не жёсткий |
| `POST /auth` с неверным паролем → 403 | 200 + `{"reason":"Bad credentials"}` | Проверяю отсутствие `token` и наличие `reason`, статус не проверяю |
| `GET /booking` → объекты с полями | Массив коротких объектов `{bookingid}` | Проверяю ID в списке, структуру — в детальном запросе |
| `GET /booking/{id}` → ровно 6 ключей | `additionalneeds` может отсутствовать | Заменил `have.all.keys` на `include.all.keys` |
| Фильтр `?firstname=Jim` → имена в ответе | Только ID | Добавил отдельный запрос, который берёт ID из фильтра и проверяет имя в карточке |

Это хороший пример того, почему ассерты надо писать по фактическому контракту API,
а не по «красивому» представлению из документации. Все правки внесены в коллекцию,
поэтому повторный прогон зелёный.

## Что демонстрирует коллекция

- Проверка статус-кодов, времени отклика и структуры JSON.
- Позитивные и негативные сценарии (403, 404, malformed JSON).
- Передача данных между запросами через переменные (`bookingId`, `token`).
- Авторизация через `Cookie` и pre-request скрипты.
- Проверки целостности данных (эхо созданного объекта).

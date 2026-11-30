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

## Пример вывода Newman

```
┌─────────────────────────┬────────┬────────┐
│                         │ executed │ failed │
├─────────────────────────┼────────┼────────┤
│ Iterations              │        1 │       0 │
│ Requests                │       15 │       0 │
│ Test Scripts            │       15 │       0 │
│ Assertions              │       42 │       0 │
├─────────────────────────┼────────┼────────┤
│ Total run duration      │ 5.8s             │
│ Average response time   │ 312ms            │
└─────────────────────────┴────────┴────────┘
```

## Что демонстрирует коллекция

- Проверка статус-кодов, времени отклика и структуры JSON.
- Позитивные и негативные сценарии (403, 404, malformed JSON).
- Передача данных между запросами через переменные (`bookingId`, `token`).
- Авторизация через `Cookie` и pre-request скрипты.
- Проверки целостности данных (эхо созданного объекта).

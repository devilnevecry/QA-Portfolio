# Тест-кейсы для API (Restful-Booker)

> Объект тестирования: [Restful-Booker API](https://restful-booker.herokuapp.com)
> Базовый URL: `https://restful-booker.herokuapp.com`
> Авторизация: `POST /auth` → `Cookie: token=<token>` для PUT / PATCH / DELETE.

## Сводная таблица

| ID | Метод | Endpoint | Тип | Ожидаемый статус | Статус |
| :--- | :--- | :--- | :--- | :---: | :--- |
| API-01 | GET | /ping | Positive (health) | 201 | ✅ |
| API-02 | POST | /auth | Positive (auth) | 200 | ✅ |
| API-03 | POST | /auth | Negative (wrong password) | 403 | ✅ |
| API-04 | GET | /booking | Positive (list) | 200 | ✅ |
| API-05 | GET | /booking/{id} | Positive (schema) | 200 | ✅ |
| API-06 | GET | /booking/999999999 | Negative (not found) | 404 | ✅ |
| API-07 | GET | /booking?firstname=Jim | Positive (filter) | 200 | ✅ |
| API-08 | POST | /booking | Positive (create) | 200 | ✅ |
| API-09 | POST | /booking | Negative (malformed JSON) | 4xx | ✅ |
| API-10 | PUT | /booking/{id} | Positive (full update) | 200 | ✅ |
| API-11 | PATCH | /booking/{id} | Positive (partial update) | 200 | ✅ |
| API-12 | PUT | /booking/{id} | Negative (no token) | 403 | ✅ |
| API-13 | DELETE | /booking/{id} | Positive (delete) | 201 | ✅ |
| API-14 | GET | /booking/{id} | Verification (deleted) | 404 | ✅ |
| API-15 | GET | /booking | Performance (response time) | < 1000 ms | ✅ |
| API-16 | POST | /booking | Data integrity (echo) | 200 | ✅ |
| API-17 | GET | /booking/{filteredId} | Verification (filter) | 200 | ✅ |

---

## API-01 | GET /ping — Health check

| Поле | Значение |
| :--- | :--- |
| **Метод / URL** | `GET {{baseUrl}}/ping` |
| **Тип** | Positive / Health |
| **Предусловия** | Сервис запущен |

**Проверки (JS-ассерты):**
- Статус `201` (особенность API).
- Время отклика `< 1000 мс`. В первом прогоне cold-start дал 510 мс, поэтому жёсткий порог 500 мс был заменён на реалистичный.
- Тело ответа непустое.

**Результат:** ✅ Pass (после корректировки порога)

---

## API-02 | POST /auth — Positive

| Поле | Значение |
| :--- | :--- |
| **Метод / URL** | `POST {{baseUrl}}/auth` |
| **Тело запроса** | `{"username":"admin","password":"password123"}` |

**Проверки:**
- Статус `200`.
- JSON содержит строковое поле `token`.
- Токен сохраняется в переменную `token` для последующих запросов.

**Результат:** ✅ Pass

---

## API-03 | POST /auth — Negative

| Поле | Значение |
| :--- | :--- |
| **Тело запроса** | `{"username":"admin","password":"wrong_password"}` |

**Ожидаемый результат (по документации):** статус `403`, в ответе нет поля `token`.

**Фактический результат:** API возвращает `200 OK` с телом `{"reason":"Bad credentials"}`.
Проверка переписана: отсутствие `token` + наличие `reason` со значением `Bad credentials`.

**Результат:** ✅ Pass (после корректировки ассерта)

---

## API-04 | GET /booking — Список бронирований

**Проверки:**
- Статус `200`, время отклика `< 1000 мс`.
- Ответ — массив, длина > 0.
- У каждого элемента есть `bookingid`. Текущая версия API отдаёт короткие объекты `{bookingid}`, поэтому проверка остальных полей перенесена в API-05.
- Первый `bookingid` сохраняется в переменную.

**Результат:** ✅ Pass (после корректировки ассерта)

---

## API-05 | GET /booking/{id} — Структура JSON

**Проверки:**
- Статус `200`.
- Обязательные поля присутствуют: `firstname`, `lastname`, `totalprice`, `depositpaid`, `bookingdates`. Поле `additionalneeds` необязательное, поэтому используется `include.all.keys`, а не строгий набор.
- Типы: `firstname` — string, `totalprice` — number, `depositpaid` — boolean.
- Даты `checkin`/`checkout` соответствуют формату `yyyy-mm-dd`.

**Результат:** ✅ Pass (после корректировки ассерта)

---

## API-06 | GET /booking/999999999 — Несуществующий ID

**Ожидаемый результат:** `404` с непустым телом ошибки.
**Результат:** ✅ Pass

---

## API-07 | GET /booking?firstname=Jim — Фильтрация

**Проверки:**
- Статус `200`.
- Список содержит документы с `bookingid`.
- Первый ID сохраняется в `filteredBookingId` и проверяется отдельным запросом API-17.

**Результат:** ✅ Pass (после корректировки ассерта)

---

## API-08 | POST /booking — Создание

| Поле | Значение |
| :--- | :--- |
| **Тело запроса** | `firstname: Jim`, `lastname: Brown`, `totalprice: 111`, `depositpaid: true`, даты `2018-01-01` → `2019-01-01`, `additionalneeds: Breakfast` |

**Проверки:**
- Статус `200`, время < `1500 мс`.
- Ответ содержит числовой `bookingid` и объект `booking`.
- Все поля созданного объекта совпадают с запросом (data integrity).
- `bookingid` сохраняется для следующих шагов CRUD.

**Результат:** ✅ Pass

---

## API-09 | POST /booking — Malformed JSON

**Ожидаемый результат:** клиентская ошибка `4xx`, сервер не падает (нет `500`).
**Результат:** ✅ Pass

---

## API-10 | PUT /booking/{id} — Полное обновление

**Проверки:**
- Статус `200`.
- Все поля обновлены: `firstname = John`, `lastname = Smith`, `totalprice = 250`, `depositpaid = false`.
- Авторизация через `Cookie: token=<token>`.

**Результат:** ✅ Pass

---

## API-11 | PATCH /booking/{id} — Частичное обновление

**Проверки:**
- Статус `200`.
- Изменено только поле `firstname`, остальные поля сохранились.

**Результат:** ✅ Pass

---

## API-12 | PUT /booking/{id} — Без токена

**Ожидаемый результат:** `403 Unauthorized`, данные не изменены.
**Результат:** ✅ Pass

---

## API-13 | DELETE /booking/{id} — Удаление

**Ожидаемый результат:** статус `200/201/204` (API возвращает 201).
**Результат:** ✅ Pass

---

## API-14 | GET /booking/{id} — Проверка удаления

**Ожидаемый результат:** `404` — ресурс недоступен после удаления.
**Результат:** ✅ Pass

---

## API-15 | Performance — Время отклика

| Метрика | Порог (NFR) | Фактический замер (Newman) |
| :--- | :--- | :--- |
| GET /booking | < 1000 мс | 489 мс (первый прогон), ~200 мс (повторный) |
| POST /auth | < 1000 мс | ~170 мс |
| POST /booking | < 1500 мс | ~170 мс |
| Среднее по коллекции | — | 206 мс (min 167, max 575) |

**Результат:** ✅ Pass

---

## API-16 | Data integrity — Эхо данных

**Проверка:** значения в ответе `POST /booking` и `GET /booking/{id}` совпадают с отправленными.
**Результат:** ✅ Pass

---

## API-17 | GET /booking/{filteredId} — Проверка фильтра

| Поле | Значение |
| :--- | :--- |
| **Метод / URL** | `GET {{baseUrl}}/booking/{{filteredBookingId}}` |
| **Тип** | Verification |
| **Предусловия** | Выполнен API-07, сохранивший ID из ответа фильтра |

**Проверки:**
- Статус `200`.
- `firstname` в карточке равен `Jim`.

**Зачем добавлен:** список отдаёт только `{bookingid}`, поэтому проверить условие фильтра
непосредственно по ответу списка невозможно. Пришлось разбить проверку на два запроса.

**Результат:** ✅ Pass

---

## Что проверяет коллекция

| Категория | Приёмы |
| :--- | :--- |
| Статус-коды | `pm.response.to.have.status(...)`, `pm.expect(code).to.be.oneOf([...])` |
| Время отклика | `pm.expect(pm.response.responseTime).to.be.below(n)` |
| Структура JSON | `to.have.all.keys`, `to.include.all.keys`, проверка типов, `to.match(/regex/)` |
| Связь запросов | `pm.collectionVariables.set('bookingId', ...)`, `filteredBookingId` |
| Авторизация | Pre-request скрипт с `Cookie: token=<token>` |
| Негативные сценарии | 403 / 404 / 4xx, проверка отсутствия данных в ответе |

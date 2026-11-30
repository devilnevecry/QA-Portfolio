# Kibana / KQL — примеры запросов

> Файл `sample_logs.jsonl` содержит обезличенные логи микросервисов
> (`api-gateway`, `orders`, `payments`, `auth`) с полями формата ECS.
> Запросы ниже можно использовать в Kibana → Discover / Lens / Alerts.

## 0. Подготовка

Индекс-паттерн: `app-logs-*` (в демо — загрузить `sample_logs.jsonl` через **Stack Management → Kibana → Index Patterns / Data Views**).

Основные поля:

| Поле | Описание |
| :--- | :--- |
| `@timestamp` | Время события (ISO 8601, UTC) |
| `log.level` | INFO / WARN / ERROR |
| `service.name` | Сервис-источник |
| `trace.id` | Идентификатор распределённого трейса |
| `http.response.status_code` | HTTP-статус |
| `latency_ms` | Длительность запроса, мс |
| `error.type` | Тип ошибки |
| `event.action`, `event.outcome` | Действие и результат (для auth) |
| `url.path` | Путь запроса |

---

## 1. Базовый поиск

```kql
*
```
Все логи за выбранный диапазон времени.

```kql
service.name : "payments"
```
Только логи сервиса платежей.

```kql
service.name : "payments" and log.level : "ERROR"
```
Ошибки платежного сервиса.

---

## 2. Поиск ошибок 5xx

```kql
http.response.status_code >= 500
```
Все серверные ошибки.

```kql
http.response.status_code >= 500 and service.name : "payments"
```
5xx только в платежном сервисе (в демо — 6 событий 503).

```kql
http.response.status_code : 503 and error.type : "upstream_timeout"
```
Таймауты внешнего провайдера.

**Группировка по сервисам:**

```kql
http.response.status_code >= 500 | stats count() by service.name
```

**Группировка по типу ошибки:**

```kql
log.level : "ERROR" | stats count() by error.type
```

---

## 3. Медленные запросы (performance)

```kql
latency_ms > 3000
```
Запросы мед порога 3 секунды.

```kql
latency_ms > 3000 and service.name : "orders"
```
Медленные запросы к заказам (в демо — 2 события 14:04).

```kql
url.path : "/api/v1/checkout" and latency_ms > 1000
```
Медленный чекаут.

**Средняя и максимальная задержка по сервису (Lens / TSVB):**

```kql
* | stats avg(latency_ms), max(latency_ms) by service.name
```

---

## 4. Трейсинг по `trace.id`

```kql
trace.id : "9c1d2e7a03"
```
Все логи одного распределённого запроса — показывается цепочка
`api-gateway → orders → payments` с одним и тем же `trace.id`.

```kql
trace.id : "9c1d2e7a03" and log.level : "ERROR"
```
Только ошибки внутри конкретного трейса.

```kql
trace.id : "9c1d2e7a*" and http.response.status_code >= 500
```
Поиск по префиксу трейса (wildcard).

**Практический приём:** скопировать `trace.id` из ошибки в интерфейсе,
вставить в строку KQL и увидеть весь путь запроса — быстрее, чем ходить по сервисам.

---

## 5. Ошибки авторизации и подозрительная активность

```kql
event.action : "login" and event.outcome : "failure"
```
Неудачные попытки входа.

```kql
event.action : "login" and event.outcome : "failure" and user.email : "unknown@example.com"
```
Подозрительные попытки с одного адреса.

```kql
http.response.status_code : 401 | stats count() by user.email
```
Количество 401 по пользователям — помогает отличить брутфорс от одиночных ошибок.

---

## 6. Фильтры по тексту и наличию поля

```kql
message : *timeout*
```
Сообщения, содержащие `timeout` (wildcard внутри значения).

```kql
error.type : *
```
События, у которых поле `error.type` существует (т.е. ошибки).

```kql
not service.name : "api-gateway"
```
Исключение сервиса (эквивалент `NOT` в Lucene).

```kql
service.name : ("orders" or "payments")
```
Несколько сервисов в одном условии.

---

## 7. Диапазон времени в запросе

```kql
@timestamp >= "2026-11-28T14:03:00" and @timestamp <= "2026-11-28T14:06:00"
```
Явный временной диапазон (полезно для отчёта по инциденту).

```kql
log.level : "ERROR" and @timestamp >= "2026-11-28T14:03:00"
```
Ошибки с момента начала инцидента.

---

## 8. Примеры для алертов (Kibana Rules)

| Правило | KQL-условие | Порог |
| :--- | :--- | :--- |
| Рост 5xx | `http.response.status_code >= 500` | > 10 за 5 мин |
| Таймауты платежей | `error.type : "upstream_timeout"` | > 3 за 5 мин |
| Медленный чекаут | `url.path : "/api/v1/checkout" and latency_ms > 3000` | > 5 за 10 мин |
| Брутфорс логина | `event.outcome : "failure" and event.action : "login"` | > 20 за 5 мин |

---

## 9. KQL vs Lucene (памятка)

| Задача | KQL | Lucene |
| :--- | :--- | :--- |
| Равенство | `service.name : "orders"` | `service.name:"orders"` |
| Диапазон | `latency_ms > 3000` | `latency_ms:[3000 TO *]` |
| Wildcard | `message : *timeout*` | `message:*timeout*` |
| Исключение | `not log.level : "INFO"` | `NOT log.level:"INFO"` |
| Группировка | `service.name : ("orders" or "payments")` | `service.name:(orders OR payments)` |

> В KQL кавычки нужны только для самих значений, а группируется несколько значений в скобках — как показано выше.

---

## 10. Связь с баг-репортами

| Наблюдение в логах | Связанный дефект |
| :--- | :--- |
| 500 на checkout при 503 payments | [`BUG-008`](../02_Bug_Reports/Bug_Reports.md) — медленный/нестабильный чекаут |
| Рост 401 на логине | Независимый эпизод; `BUG-002` (скрытая валидация) закрыт как Not a Bug |
| `latency_ms > 3000` у `performance_glitch_user` | `BUG-008` — медленный чекаут |

Полный разбор инцидента: [`Log_Analysis_Report.md`](./Log_Analysis_Report.md).

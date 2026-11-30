# Шаблон баг-репорта

> Копируйте этот файл для каждого нового дефекта.
> Заполняйте все поля: пустые поля — явно указывайте `N/A` или `TBD`.

---

## `[KEY-ID]` | `[Краткое описание проблемы]`

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-XXX |
| **Summary** | [Кратко: что не работает] |
| **Project** | [Название проекта] |
| **Issue Type** | Bug |
| **Status** | Open |
| **Resolution** | Unresolved |
| **Severity** | [Blocker / Critical / Major / Minor / Trivial] |
| **Priority** | [Highest / High / Medium / Low] |
| **Affects Version/s** | [Версия, где воспроизводится] |
| **Fix Version/s** | [Планируемая версия исправления] |
| **Component** | [Модуль: Login / Cart / Checkout / API / ...] |
| **Labels** | `[метка1]`, `[метка2]` |
| **Reporter** | devilnevecry |
| **Assignee** | Dev Team / ответственный разработчик |
| **Created / Updated** | [ДД.ММ.ГГГГ] |

### Environment

| Параметр | Значение |
| :--- | :--- |
| OS | [Windows 11 / macOS 14 / Android 14 ...] |
| Browser / version | [Chrome 120 / Firefox 121 / Safari 17 ...] |
| URL / Endpoint | [https://... или GET /api/v1/...] |
| Build / commit | [1.0.0 / abc1234] |
| User / role | [standard_user / admin / ...] |
| Network | [Wi-Fi 50 Мбит/с / 4G / offline] |

### Steps to Reproduce

1. [Шаг 1]
2. [Шаг 2]
3. [Шаг 3]
4. [Шаг N]

### Expected Result

- [Что должно произойти, согласно требованиям]

### Actual Result

- [Что происходит на самом деле]
- [Код ошибки / текст сообщения / статус HTTP, если применимо]

### Additional Info

- **Воспроизводимость:** [стабильно (5/5) / периодически (2/5) / не воспроизводится]
- **Console / Logs:** [текст ошибки из DevTools, Kibana, серверных логов]
- **Влияние:** [на пользователя / данные / деньги / другие модули]
- **Предполагаемая причина:** [гипотеза, если есть]
- **Связанные требования / тест-кейсы:** [REQ-XXX, TC-XXX]

### Workaround

- [Обходной путь для пользователя] — или `N/A`, если отсутствует.

### Attachments

- `evidence/KEY-ID_screenshot.png`
- `evidence/KEY-ID_video.mp4`
- `evidence/KEY-ID_logs.txt`

### Checklist перед отправкой

- [ ] Заголовок короткий и информативный (≤ 80 символов)
- [ ] Указаны версия и окружение
- [ ] Шаги воспроизведения полные и пронумерованные
- [ ] Ожидаемый результат отличается от фактического
- [ ] Severity и Priority обоснованы (см. матрицу в `Bug_Reports.md`)
- [ ] Приложены скриншоты/логи/видео
- [ ] Проверено, что баг ещё не заведён (поиск по ключевым словам)
- [ ] Указан workaround или его отсутствие

# Баг-репорты (Jira-style)

> Примеры оформления дефектов в стиле Jira: окружение, шаги воспроизведения,
> Severity / Priority, фактический и ожидаемый результаты, доказательная база.

## Легенда

### Severity (серьёзность — техническое воздействие)

| Уровень | Описание |
| :--- | :--- |
| **Blocker** | Полная блокировка работы, нет обходного пути |
| **Critical** | Критический сбой, потеря данных/денег, обходного пути нет |
| **Major** | Существенный сбой основной функции, есть обходной путь |
| **Minor** | Незначительный дефект, не влияет на критический путь |
| **Trivial** | Косметика, опечатки, мелкие UI-недочёты |

### Priority (приоритет — очередность исправления)

| Уровень | Описание |
| :--- | :--- |
| **Highest** | Исправить немедленно, блокирует релиз |
| **High** | Исправить в текущем спринте |
| **Medium** | Запланировать в ближайшем спринте |
| **Low** | Исправить по возможности |

### Матрица Severity × Priority

|  | Highest | High | Medium | Low |
| :--- | :--- | :--- | :--- | :--- |
| **Blocker** | ✅ |  |  |  |
| **Critical** | ✅ | ✅ |  |  |
| **Major** |  | ✅ | ✅ |  |
| **Minor** |  |  | ✅ | ✅ |
| **Trivial** |  |  |  | ✅ |

---

## BUG-001 | [Major / High] Сумма в корзине не пересчитывается после удаления товара

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-001 |
| **Summary** | Cart total is not recalculated after removing an item |
| **Project** | Sauce Demo |
| **Issue Type** | Bug |
| **Status** | Open |
| **Resolution** | Unresolved |
| **Severity** | Major |
| **Priority** | High |
| **Affects Version/s** | 1.0.0 |
| **Component** | Cart / Checkout |
| **Labels** | `regression`, `calculation`, `cart` |
| **Reporter** | devilnevecry |
| **Assignee** | Dev Team |
| **Created / Updated** | 30.11.2026 |

**Environment:**
- OS: Windows 11 (22H2), build 22621
- Browser: Google Chrome 120.0.6099.109 (64-bit)
- URL: https://www.saucedemo.com
- User: `standard_user`
- Build: 1.0.0

**Steps to Reproduce:**
1. Авторизоваться: `standard_user / secret_sauce`.
2. Добавить в корзину товары «Sauce Labs Backpack» ($29.99) и «Sauce Labs Bike Light» ($9.99).
3. Перейти в корзину (`/cart.html`).
4. Нажать **Remove** у товара «Sauce Labs Backpack».
5. Нажать **Checkout** → **Continue** → открыть шаг обзора заказа.

**Expected Result:**
- В обзоре заказа отображается только оставшийся товар.
- `Item total = $9.99`, `Tax (8%) = $0.80`, `Total = $10.79`.

**Actual Result:**
- В обзоре заказа отображается только оставшийся товар, однако `Item total` остаётся `$39.98`,
  `Total` = `$43.18` — сумма не пересчитана после удаления позиции.

**Additional Info:**
- Воспроизводится стабильно (5/5 прогонов).
- Проблема проявляется только если удаление выполняется на странице корзины.
  Удаление кнопкой **Remove** прямо в каталоге пересчитывает сумму корректно.
- В консоли браузера ошибок нет.

**Workaround:**
- Обновить страницу (F5) после удаления товара — сумма пересчитывается.

**Attachments:**
- `evidence/BUG-001_cart_total_after_remove.png`
- `evidence/BUG-001_repro.mp4`

**Связанные тест-кейсы:** TC-07, TC-12.

---

## BUG-002 | [Major / Medium] Ошибка валидации не отображается при пустых полях логина

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-002 |
| **Summary** | No validation message shown when login form is submitted empty |
| **Issue Type** | Bug |
| **Status** | Open |
| **Severity** | Major |
| **Priority** | Medium |
| **Component** | Authorization |
| **Labels** | `validation`, `login`, `ux` |
| **Environment** | Chrome 120 / Windows 11 / Firefox 121 / macOS 14 |
| **Reporter** | devilnevecry |

**Steps to Reproduce:**
1. Открыть https://www.saucedemo.com.
2. Не заполняя поля, нажать **Login**.

**Expected Result:**
- Под формой отображается сообщение: `Epic sadface: Username is required`.

**Actual Result:**
- Сообщение появляется на ~50 мс и сразу исчезает; пользователь видит форму без ошибки.
  При повторном нажатии ошибка не отображается вовсе.

**Additional Info:**
- Воспроизводится в Chrome и Firefox.
- При заполненном логине и пустом пароле сообщение «Password is required» отображается корректно.

**Workaround:** Ввести и удалить символ в поле логина, затем нажать Login повторно.

**Attachments:** `evidence/BUG-002_empty_login.gif`

**Связанные тест-кейсы:** TC-04.

---

## BUG-003 | [Minor / Low] Дублирование карточек товара в каталоге (`problem_user`)

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-003 |
| **Summary** | Duplicated product cards in inventory for `problem_user` |
| **Issue Type** | Bug |
| **Status** | Open |
| **Severity** | Minor |
| **Priority** | Low |
| **Component** | Catalog |
| **Labels** | `test-user`, `catalog` |
| **Environment** | Chrome 120 / Windows 11 |
| **Steps to Reproduce:** | |
| 1. Авторизоваться `problem_user / secret_sauce`. | |
| 2. Открыть `/inventory.html`. | |

**Expected Result:**
- Отображается 6 уникальных карточек товаров, как у `standard_user`.

**Actual Result:**
- Некоторые товары отображаются по два раза; общее количество карточек > 6.

**Workaround:** Использовать `standard_user` для основных сценариев.

**Attachments:** `evidence/BUG-003_duplicated_products.png`

---

## BUG-004 | [Minor / Low] Некорректные изображения товаров (`problem_user`)

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-004 |
| **Summary** | Product images do not match product names for `problem_user` |
| **Issue Type** | Bug |
| **Status** | Open |
| **Severity** | Minor |
| **Priority** | Low |
| **Component** | Catalog / UI |
| **Labels** | `test-user`, `ui`, `ui-mismatch` |
| **Environment** | Chrome 120 / Windows 11 |
| **Steps to Reproduce:** | |
| 1. Авторизоваться `problem_user / secret_sauce`. | |
| 2. Открыть каталог. | |
| 3. Сравнить изображения с названиями товаров. | |

**Expected Result:**
- Изображение соответствует товару (например, рюкзак для «Sauce Labs Backpack»).

**Actual Result:**
- У части товаров изображения не соответствуют названию или не загружаются
  (`img.naturalWidth === 0`).

**Found by:** Exploratory testing (см. `Test_Design_Techniques.md`, эвристика «Data/Function»).

**Attachments:** `evidence/BUG-004_images_mismatch.png`

---

## BUG-005 | [Minor / Low] Сортировка по цене не работает (`problem_user`)

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-005 |
| **Summary** | Price sorting returns incorrect order for `problem_user` |
| **Issue Type** | Bug |
| **Status** | Open |
| **Severity** | Minor |
| **Priority** | Low |
| **Component** | Catalog |
| **Labels** | `test-user`, `sorting` |
| **Environment** | Chrome 120 / Windows 11 |
| **Steps to Reproduce:** | |
| 1. Авторизоваться `problem_user / secret_sauce`. | |
| 2. Выбрать в селекторе «Price (low to high)». | |
| 3. Зафиксировать порядок цен. | |

**Expected Result:**
- Цены отсортированы по возрастанию.

**Actual Result:**
- Порядок цен не соответствует выбранной сортировке.

**Workaround:** Проверять сортировку под `standard_user`.

**Attachments:** `evidence/BUG-005_sorting.png`

---

## BUG-006 | [Major / Medium] Почтовый индекс принимает нечисловые значения

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-006 |
| **Summary** | Postal Code field accepts alphabetic characters |
| **Issue Type** | Bug |
| **Status** | Open |
| **Severity** | Major |
| **Priority** | Medium |
| **Component** | Checkout |
| **Labels** | `validation`, `checkout`, `data-integrity` |
| **Environment** | Chrome 120 / Windows 11 / Safari 17 / macOS 14 |
| **Steps to Reproduce:** | |
| 1. Добавить товар в корзину и нажать **Checkout**. | |
| 2. Заполнить First Name = `Ivan`, Last Name = `Petrov`. | |
| 3. В Postal Code ввести `abc`. | |
| 4. Нажать **Continue**. | |

**Expected Result:**
- Ошибка валидации: «Postal Code must contain digits only», переход к шагу №2 заблокирован.

**Actual Result:**
- Форма принимает значение `abc`, оформление продолжается. Заказ создаётся с невалидным индексом.

**Additional Info:**
- Потенциальное влияние: невалидные данные попадают в заказы и в аналитику;
  при интеграции со службой доставки это может привести к ошибкам.
- Требуется уточнение требований: допустим ли буквенно-цифровой формат (например, UK postcode).

**Workaround:** Нет (валидация на клиенте отсутствует).

**Attachments:** `evidence/BUG-006_postal_code.png`

**Связанные тест-кейсы:** TC-11.

---

## BUG-007 | [Major / Medium] Перекрытие элементов на мобильном вьюпорте 390×844

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-007 |
| **Summary** | "Add to cart" button overlaps product name on mobile 390px |
| **Issue Type** | Bug |
| **Status** | Open |
| **Severity** | Major |
| **Priority** | Medium |
| **Component** | UI / Responsive |
| **Labels** | `responsive`, `ui`, `mobile` |
| **Environment** | iPhone 12/13 emulation (390×844), Chrome DevTools; Android 14 / Chrome 120 |
| **Steps to Reproduce:** | |
| 1. Открыть приложение на вьюпорте 390×844. | |
| 2. Авторизоваться `standard_user / secret_sauce`. | |
| 3. Прокрутить каталог до карточки «Sauce Labs Bolt T-Shirt». | |

**Expected Result:**
- Название товара и кнопка не перекрываются, текст полностью читается, кнопка кликабельна.

**Actual Result:**
- Кнопка «Add to cart» наезжает на название товара; часть текста недоступна для прочтения.
- В горизонтальном скролле нет необходимости, но клик по тексту иногда попадает по кнопке.

**Workaround:** Увеличить вьюпорт до ≥ 430 px или использовать desktop-версию.

**Attachments:** `evidence/BUG-007_mobile_overlap.png`

**Связанные тест-кейсы:** TC-14.

---

## BUG-008 | [Minor / Low] Превышение времени отклика при оформлении заказа (`performance_glitch_user`)

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-008 |
| **Summary** | Checkout completion takes >5 seconds for `performance_glitch_user` |
| **Issue Type** | Bug |
| **Status** | Open |
| **Severity** | Minor |
| **Priority** | Low |
| **Component** | Performance |
| **Labels** | `performance`, `slow-response` |
| **Environment** | Chrome 120 / Windows 11, сеть: Wi-Fi 50 Мбит/с |
| **Steps to Reproduce:** | |
| 1. Авторизоваться `performance_glitch_user / secret_sauce`. | |
| 2. Добавить товар, пройти **Checkout** → **Finish**. | |
| 3. Замерять время до появления «Thank you for your order!». | |

**Expected Result:**
- Экран подтверждения отображается ≤ 2 сек (NFR).

**Actual Result:**
- Время отклика 5–7 секунд без индикатора загрузки.

**Additional Info:**
- Поведение воспроизводится стабильно у специального тестового пользователя.
- Для обычных пользователей время < 1 сек.
- Рекомендация: добавить спиннер и обработать таймаут на клиенте.

**Attachments:** `evidence/BUG-008_timing.png`

---

## BUG-009 | [Trivial / Low] Отсутствует ALT-атрибут у изображений товаров

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-009 |
| **Summary** | Product images are missing meaningful ALT text |
| **Issue Type** | Bug |
| **Status** | Open |
| **Severity** | Trivial |
| **Priority** | Low |
| **Component** | Accessibility |
| **Labels** | `a11y`, `wcag`, `ui` |
| **Environment** | Chrome 120 / Windows 11 + NVDA 2023.3 |
| **Steps to Reproduce:** | |
| 1. Авторизоваться `standard_user / secret_sauce`. | |
| 2. Включить скринридер (NVDA) и открыть каталог. | |
| 3. Перемещаться по изображениям товаров. | |

**Expected Result:**
- Скринридер озвучивает назначение изображения (например, «Sauce Labs Backpack»).

**Actual Result:**
- Изображения озвучиваются как «графика» без описания; ALT пустой или отсутствует.

**Impact:** Нарушение WCAG 2.1 AA (1.1.1 Non-text Content).

**Recommendation:** Добавить `alt="{название товара}"` для всех изображений каталога.

**Attachments:** `evidence/BUG-009_alt.png`

---

## Сводка дефектов

| Key | Severity | Priority | Component | Status |
| :--- | :--- | :--- | :--- | :--- |
| BUG-001 | Major | High | Cart / Checkout | Open |
| BUG-002 | Major | Medium | Authorization | Open |
| BUG-003 | Minor | Low | Catalog | Open |
| BUG-004 | Minor | Low | Catalog / UI | Open |
| BUG-005 | Minor | Low | Catalog | Open |
| BUG-006 | Major | Medium | Checkout | Open |
| BUG-007 | Major | Medium | UI / Responsive | Open |
| BUG-008 | Minor | Low | Performance | Open |
| BUG-009 | Trivial | Low | Accessibility | Open |

**Итого:** 9 дефектов — 4 Major, 4 Minor, 1 Trivial.
**Рекомендация по релизу:** No-Go до исправления BUG-001 (расхождение сумм) и BUG-002 (скрытая валидация логина).

> Шаблон для новых багов: [`Bug_Report_Template.md`](./Bug_Report_Template.md).

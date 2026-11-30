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

## BUG-001 | [Major / High] Подозрение на неверный пересчёт суммы — Closed, Not a Bug

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-001 |
| **Summary** | Suspected stale cart total after removing an item — not reproduced |
| **Issue Type** | Bug |
| **Status** | Closed |
| **Resolution** | Not a Bug |
| **Severity** | Major |
| **Priority** | High |
| **Component** | Cart / Checkout |
| **Labels** | `regression`, `calculation`, `false-positive` |
| **Environment** | Chrome 120 / Windows 11, 1920×1080, Playwright |

**Шаги проверки:**
1. Воспроизвести сценарий «добавить 2 товара → удалить один в корзине → чекаут» через `capture_evidence.py`.
2. Зафиксировать значения `Item total`, `Tax`, `Total` на шаге обзора.

**Ожидалось (по исходной гипотезе):** сумма остаётся $39.98, Total $43.18.

**Фактически:**
- В корзине после удаления остаётся ровно один товар: `Sauce Labs Bike Light`.
- `Item total = $9.99`, `Tax = $0.80`, `Total = $10.79` — пересчёт корректен.
- Повторный прогон с явными ожиданиями (`expect(...).to_have_count(2)`) дал тот же результат.

**Доказательства:**
- `13_Evidence/artifacts/05_checkout_after_remove_1920x1080.png` — экран обзора с корректными суммами.
- `13_Evidence/artifacts/04_cart_two_items_1920x1080.png` — состояние до удаления.

**Вывод:** дефект закрыт как **Not a Bug**. Первоначальное впечатление возникло из-за того,
что значения считывались до завершения SPA-рендера. Урок: сначала ждём стабильного состояния,
потом фиксируем фактический результат. Автотест `test_total_calculation` остался как защита от регрессии.

---

## BUG-002 | [Major / Medium] Подозрение на скрытую валидацию логина — Closed, Not a Bug

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-002 |
| **Summary** | Suspected missing login validation message — not reproduced |
| **Issue Type** | Bug |
| **Status** | Closed |
| **Resolution** | Not a Bug |
| **Severity** | Major |
| **Priority** | Medium |
| **Component** | Authorization |
| **Labels** | `validation`, `login`, `false-positive` |
| **Environment** | Chrome 120 / Windows 11, 1920×1080 |

**Шаги проверки:**
1. Открыть форму логина, нажать **Login** с пустыми полями.
2. Замерить видимость сообщения через 0, 50, 100, 300 и 1000 мс.

**Ожидалось (по исходной гипотезе):** сообщение появляется на ~50 мс и исчезает.

**Фактически:** сообщение `Epic sadface: Username is required` видимо на всех замерах
(0 / 50 / 100 / 300 / 1000 мс) и остаётся на экране.

**Доказательства:**
- `13_Evidence/artifacts/02_login_validation_1920x1080.png` — ошибка отображается через 300 мс после клика.
- Автотест `test_login_with_empty_fields` проходит стабильно.

**Вывод:** дефект закрыт как **Not a Bug**. Первоначальное наблюдение, вероятно, было связано
с анимацией появления ошибки в момент клика. Теперь в чек-листе зафиксировано: проверять сообщение
после завершения анимации, а не в момент нажатия.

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

**Связанные тест-кейсы:** TC-11.

---

## BUG-007 | [Major / Medium] Подозрение на перекрытие на мобильном — Closed, Not a Bug

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-007 |
| **Summary** | Suspected overlap of "Add to cart" and product name — not reproduced |
| **Issue Type** | Bug |
| **Status** | Closed |
| **Resolution** | Not a Bug |
| **Severity** | Major |
| **Priority** | Medium |
| **Component** | UI / Responsive |
| **Labels** | `responsive`, `mobile`, `false-positive` |
| **Environment** | Playwright emulation: iPhone 12 (390×844), iPhone SE, Pixel 7, Galaxy S21 |

**Шаги проверки:**
1. Запустить `12_Mobile_Testing/test_mobile.py::test_product_name_and_button_do_not_overlap`.
2. Замерить bounding box названия товара и кнопки на 4 профилях.

**Ожидалось:** кнопка перекрывает название на 390 px.

**Фактически:** вертикальное пересечение отрицательное на всех профилях
(−167 px для iPhone 12/Pixel 7, −187 px для iPhone SE/Galaxy S21). Кнопка расположена
ниже названия, текст читается полностью, горизонтального скролла нет.

**Вывод:** дефект закрыт как **Not a Bug**. Настоящая мобильная проблема — размеры тач-целей,
она описана отдельно в **BUG-010**. TC-14 разблокирован и переведён в Pass.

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

---

## BUG-009 | [Trivial / Low] Подозрение на отсутствие ALT-атрибутов — Closed, Not a Bug

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-009 |
| **Summary** | Suspected missing ALT text on product images — not reproduced |
| **Issue Type** | Bug |
| **Status** | Closed |
| **Resolution** | Not a Bug |
| **Severity** | Trivial |
| **Priority** | Low |
| **Component** | Accessibility |
| **Labels** | `a11y`, `wcag`, `false-positive` |
| **Environment** | Chrome 120 / Windows 11, axe-core 4.10.2 |

**Шаги проверки:**
1. Запустить `11_Accessibility/axe_check.py` на страницах логина и каталога.
2. Посмотреть правила WCAG 2.1 A/AA в `artifacts/axe-results.json`.

**Ожидалось:** нарушение 1.1.1 Non-text Content — у изображений нет осмысленного ALT.

**Фактически:** axe-core не нашёл ни одного нарушения:
- логин: 0 violations / 18 passes;
- каталог: 0 violations / 26 passes / 1 incomplete.

В DOM у изображений товаров есть `alt="Sauce Labs Backpack"` и т.п. — как и у кнопки меню
(`alt="Open Menu"`). Первоначальное наблюдение было сделано визуально и не подтвердилось.

**Вывод:** дефект закрыт как **Not a Bug**. Оставил запись в репозитории специально,
чтобы показать, что я закрываю неподтверждённые находки, а не только открываю баги.
Единичный `incomplete` на каталоге требует ручной проверки, но не является нарушением.

---

## BUG-010 | [Minor / Medium] Тач-цели мобильных элементов меньше 44×44 px

| Поле | Значение |
| :--- | :--- |
| **Key** | BUG-010 |
| **Summary** | Mobile touch targets are smaller than 44x44 px |
| **Issue Type** | Bug |
| **Status** | Open |
| **Severity** | Minor |
| **Priority** | Medium |
| **Component** | UI / Mobile |
| **Labels** | `mobile`, `touch`, `wcag-2.5.5`, `ui` |
| **Environment** | Playwright emulation: iPhone 12 (390×844), iPhone SE (375×667), Pixel 7 (412×915), Galaxy S21 (360×800) |

**Шаги воспроизведения:**
1. Открыть каталог на любом из 4 мобильных профилей (`12_Mobile_Testing/conftest.py`).
2. Замерить `getBoundingClientRect()` у интерактивных элементов.
3. Сравнить с рекомендуемым минимумом 44×44 px.

**Expected Result:**
- Все интерактивные элементы имеют тач-цель не менее 44×44 px.

**Actual Result:**

| Элемент | Размер | Где |
| :--- | :--- | :--- |
| Кнопка «Open Menu» | 20×20 px | Шапка, все 4 профиля |
| Пункты бокового меню | высота 41 px | All Items, About, Logout, Reset App State |
| Кнопка «Add to cart» | высота 34 px | Каждая карточка товара |

**Влияние:** сложность попадания пальцем, особенно на iPhone SE и Galaxy S21;
риск случайного тапа по соседнему элементу. Рекомендация WCAG 2.5.5 (AAA) и Apple HIG / Material Design.

**Воспроизводимость:** стабильно, 4/4 профиля.
**Доказательство:** `12_Mobile_Testing/artifacts/mobile-first-run.log` — 4 failed на размере «Add to cart»;
в итоговом прогоне три теста переведены в `xfail(strict=True)` с указанием этого бага.

**Рекомендация:** увеличить минимальные размеры до 44×44 px (или добавить невидимый padding,
расширяющий область нажатия), не меняя визуальный размер иконок.

**Связанные артефакты:** `12_Mobile_Testing/Mobile_Checklist.md` (M-07…M-10),
`Mobile_Test_Plan.md` (раздел 6).

---

## Сводка дефектов

| Key | Severity | Priority | Component | Status |
| :--- | :--- | :--- | :--- | :--- |
| BUG-001 | Major | High | Cart / Checkout | Closed (Not a Bug) |
| BUG-002 | Major | Medium | Authorization | Closed (Not a Bug) |
| BUG-003 | Minor | Low | Catalog | Open |
| BUG-004 | Minor | Low | Catalog / UI | Open |
| BUG-005 | Minor | Low | Catalog | Open |
| BUG-006 | Major | Medium | Checkout | Open |
| BUG-007 | Major | Medium | UI / Responsive | Closed (Not a Bug) |
| BUG-008 | Minor | Low | Performance | Open |
| BUG-009 | Trivial | Low | Accessibility | Closed (Not a Bug) |
| BUG-010 | Minor | Medium | UI / Mobile | Open |

**Итого:** 10 зарегистрированных находок — 6 открытых (1 Major, 5 Minor) и 4 закрытые как Not a Bug
(BUG-001, 002, 007, 009 — гипотезы опровергнуты замерами и скриншотами).

**Рекомендация по релизу:** **Go с условиями**. Критических дефектов нет; единственный открытый Major
(BUG-006 — почтовый индекс принимает буквы) требует уточнения требования, а не срочного хотфикса.
Перед релизом запланировать исправление тач-целей (BUG-010) и уточнить формат postal code.

> Шаблон для новых багов: [`Bug_Report_Template.md`](./Bug_Report_Template.md).

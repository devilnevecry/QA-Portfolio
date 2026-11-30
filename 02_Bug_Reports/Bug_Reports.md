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
| **Reporter** | QA Engineer |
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
| **Reporter** | QA Engineer |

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
| BUG-001 | Major | High | Cart / Checkout | Open |
| BUG-002 | Major | Medium | Authorization | Open |
| BUG-003 | Minor | Low | Catalog | Open |
| BUG-004 | Minor | Low | Catalog / UI | Open |
| BUG-005 | Minor | Low | Catalog | Open |
| BUG-006 | Major | Medium | Checkout | Open |
| BUG-007 | Major | Medium | UI / Responsive | Closed (Not a Bug) |
| BUG-008 | Minor | Low | Performance | Open |
| BUG-009 | Trivial | Low | Accessibility | Closed (Not a Bug) |
| BUG-010 | Minor | Medium | UI / Mobile | Open |

**Итого:** 10 зарегистрированных находок — 8 открытых (3 Major, 5 Minor) и 2 закрытые как Not a Bug.
**Рекомендация по релизу:** No-Go до исправления BUG-001 (расхождение сумм) и BUG-002 (скрытая валидация логина).

> Шаблон для новых багов: [`Bug_Report_Template.md`](./Bug_Report_Template.md).

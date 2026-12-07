# Мобильное тестирование

## Файлы

| Файл | Назначение |
| :--- | :--- |
| `generate_mobile_data.py` | Генератор профилей устройств, сетей, локалей и телефонов (seed=42) |
| `Mobile_Checklist.md` | Чек-лист: вёрстка, тач, сценарии, сеть, локаль |
| `Mobile_Test_Plan.md` | Стратегия эмуляция vs реальные устройства, матрица, метрики |
| `Appium_Capabilities.md` | Готовые capabilities для реальных iOS/Android |
| `MOBILE_TESTING_GUIDE.md` | Подробное руководство: Android Studio, Xcode, TestFlight, как вернуться к мобильным тестам через месяц |
| `conftest.py` | Фикстуры мобильного контекста Playwright (`is_mobile=True`, `has_touch=True`) |
| `test_mobile.py` | 8 параметризованных тестов × 4 профиля |
| `artifacts/mobile-test-data.json` | 5 профилей, 5 сетей, 4 локали, 12 телефонов, 8 индексов |
| `artifacts/mobile-first-run.log` | Первый прогон: 4 failed / 20 passed / 8 xfailed |
| `artifacts/mobile-run.log` | Итог: 20 passed / 12 xfailed in 29.37s |

## Запуск

```bash
pip install -r ../05_Automation/requirements.txt
playwright install chromium

python generate_mobile_data.py
python -m pytest
```

## Что проверяется

- **Вёрстка:** отсутствие горизонтального скролла на 4 профилях и после поворота в landscape.
- **Тап-взаимодействие:** вход, добавление в корзину, полный чекаут через `tap()`.
- **Тач-цели:** размеры кнопок по сравнению с минимумом 44×44 px.
- **Регрессия BUG-007:** отдельный тест доказывает отсутствие перекрытия названия и кнопки.

## Реальные находки

1. **BUG-007 закрыт как Not a Bug.** На всех 4 профилях `overlapPx` отрицательный —
   кнопка не перекрывает название. Первоначальное наблюдение было ошибочным.
2. **BUG-010 открыт.** Кнопка «Open Menu» — 20×20 px, пункты меню — 41 px,
   «Add to cart» — 34 px. Все ниже рекомендованных 44 px.
3. Первый прогон дал 4 падения именно на размере «Add to cart». После перевода
   ожидаемого расхождения в `xfail(strict=True)` тесты зелёные, но дефект не спрятан:
   у каждого xfail в причине указан BUG-010.

## Почему xfail, а не удалённый тест

`xfail(strict=True)` — это честный способ сказать: «тест должен упасть, пока баг не исправлен».
Как только разработчик увеличит тач-цели, тест начнёт проходить, и pytest сообщит
**XPASS (strict)** — то есть автоматически даст сигнал, что баг исправлен и можно снять xfail.

## Если BUG-010 исправлен

Как только размеры тач-целей приведены к 44×44 px:

1. Снимите `@pytest.mark.xfail(strict=True)` с трёх тестов в `test_mobile.py`
   (`test_add_to_cart_touch_target_is_large_enough`, `test_menu_button_touch_target`,
   `test_sidebar_links_touch_target`).
2. Уберите `@pytest.mark.known_bug` там, где он был только ради xfail.
3. Запустите мобильные тесты: если раньше был XPASS (strict), прогоны станут зелёными
   без xfail. Оставлять xfail после исправления бага нельзя — CI упадёт с XPASS.

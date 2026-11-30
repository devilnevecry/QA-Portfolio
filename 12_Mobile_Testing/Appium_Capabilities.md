# Appium capabilities (для реальных устройств)

> Это следующий шаг после Playwright-эмуляции. Настоящие устройства в прогоне не использовались —
> конфигурация описана как готовый шаблон для фермы устройств.

## Базовые capabilities (Android, реальное устройство)

```json
{
  "platformName": "Android",
  "platformVersion": "14",
  "deviceName": "Pixel 7",
  "udid": "<device-udid>",
  "automationName": "UiAutomator2",
  "appPackage": "com.android.chrome",
  "appActivity": "com.google.android.apps.chrome.Main",
  "browserName": "Chrome",
  "noReset": true,
  "newCommandTimeout": 120
}
```

## iOS (реальное устройство, Safari)

```json
{
  "platformName": "iOS",
  "platformVersion": "17.4",
  "deviceName": "iPhone 12",
  "udid": "<device-udid>",
  "automationName": "XCUITest",
  "browserName": "Safari",
  "noReset": true,
  "newCommandTimeout": 120
}
```

## Что проверять именно на реальном устройстве

| Сценарий | Почему эмуляция не подходит |
| :--- | :--- |
| Жесты swipe/pinch | Эмуляция тапа есть, настоящей инерции нет |
| Прерывания: звонок, уведомление | Нужна реальная ОС |
| Биометрика (Face ID / отпечаток) | Нет в браузерной эмуляции |
| Реальная сеть 2G/3G и её переключение | DevTools throttling — приближение |
| Батарея и thermal throttling | Только на железе |
| WebKit/Safari vs Chromium | Playwright-эмуляция iOS всё равно работает в Chromium |

## Интеграция в CI

Для реальных устройств нужен отдельный runner с подключёнными девайсами
(например, self-hosted GitHub Actions runner + Appium server).
В публичном CI оставляю только эмуляцию — это быстро и стабильно.

## Почему пока не добавлен код Appium

Чтобы не создавать «мёртвый» код, который никто не запускает. Когда появится ферма устройств,
эти capabilities можно сразу подключить к тестам из `test_mobile.py`, заменив фикстуру браузера.

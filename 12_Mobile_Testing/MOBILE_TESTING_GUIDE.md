# Руководство по мобильному тестированию

> Этот документ поможет вспомнить (или изучить с нуля), как организовано мобильное тестирование в репозитории:
> эмуляция через Playwright, настройка Android Studio и Xcode для реальных устройств, Appium и TestFlight.
> Написан так, чтобы к нему можно было вернуться через месяц и быстро восстановить контекст.

## 1. Что есть в репозитории

| Подход | Инструмент | Где код | Реально прогонялось |
| :--- | :--- | :--- | :--- |
| Эмуляция устройств | Playwright + Pytest | `conftest.py`, `test_mobile.py` | ✅ Да (4 профиля × 8 тестов) |
| Генератор профилей/сетей | Python (stdlib) | `generate_mobile_data.py` | ✅ Да |
| Real device template | Appium capabilities | `Appium_Capabilities.md` | ⏳ Шаблон, код не добавлен |
| Тест-план и матрица устройств | Markdown | `Mobile_Test_Plan.md` | ✅ |
| Чек-лист | Markdown | `Mobile_Checklist.md` | ✅ |

## 2. Быстрый старт (эмуляция, без реальных устройств)

```bash
# 1. Зависимости (из корня репозитория)
pip install -r 05_Automation/requirements.txt
playwright install chromium

# 2. Сгенерировать данные профилей устройств
cd 12_Mobile_Testing
python generate_mobile_data.py

# 3. Запустить мобильные тесты
python -m pytest
```

Ожидаемый результат: `20 passed / 12 xfailed in ~30s` (12 xfail — это известный дефект BUG-010, тач-цели < 44×44 px).

Логи прогона:`artifacts/mobile-run.log`, первый (с ошибками): `artifacts/mobile-first-run.log`.

## 3. Android Studio — настройка для мобильного тестирования

Android Studio нужен, если хотите тестировать на реальных Android-устройствах или эмуляторах через Appium/ADB.

### 3.1 Установка
1. Скачайте Android Studio: https://developer.android.com/studio
2. Установите, при первой установке выберите компоненты:
   - Android SDK
   - Android SDK Command-line Tools (latest)
   - Android SDK Platform-Tools (adb, fastboot)
   - Android Emulator
   - Один или несколько системных образов (например, Android 14, API 34)

### 3.2 Переменные окружения (Windows/macOS/Linux)

Добавьте в `~/.bashrc`, `~/.zshrc` или системные переменные:

```bash
export ANDROID_HOME=$HOME/Library/Android/sdk        # macOS
# export ANDROID_HOME=$HOME/Android/Sdk              # Linux
# set ANDROID_HOME=%LOCALAPPDATA%\Android\Sdk        # Windows (PowerShell: [Environment]::SetEnvironmentVariable)

export PATH=$PATH:$ANDROID_HOME/platform-tools        # adb
export PATH=$PATH:$ANDROID_HOME/tools                 # emulator, avdmanager
export PATH=$PATH:$ANDROID_HOME/cmdline-tools/latest/bin  # sdkmanager
```

Проверка:
```bash
adb version
sdkmanager --version
emulator -list-avds
```

### 3.3 Создание эмулятора (AVD)

```bash
# Список доступных системных образов
sdkmanager --list | grep "system-images"

# Установка образа (пример)
sdkmanager "system-images;android-34;google_apis_playstore;x86_64"

# Создание виртуального устройства
avdmanager create avd -n Pixel_7_API34 -k "system-images;android-34;google_apis_playstore;x86_64" -d "pixel_7"

# Запуск эмулятора
emulator -avd Pixel_7_API34
```

### 3.4 Подключение реального Android-устройства
1. Включите «Отладка по USB» (Developer options → USB debugging).
2. Подключите кабелем, разрешите отладку на экране устройства.
3. Проверьте: `adb devices` — устройство должно появиться со статусом `device`.

## 4. Xcode — настройка для iOS-тейстинга

Xcode нужен для тестирования на реальных iPhone/iPad и симуляторах iOS (Safari, WebKit).

### 4.1 Установка
1. Xcode — только macOS. Установите из Mac App Store: https://apps.apple.com/app/xcode/id497799835
2. После установки запустите Xcode один раз, чтобы установились дополнительные компоненты и Xcode Command Line Tools.
3. Примите лицензию:
   ```bash
   sudo xcodebuild -license accept
   ```

### 4.2 Командные инструменты
```bash
xcode-select --install
xcodebuild -version
```

### 4.3 Симулятор iOS
```bash
# Список симуляторов
xcrun simctl list devices

# Запуск симулятора iPhone 15 (iOS 17)
open -a Simulator --args -CurrentDeviceUDID <UDID>
```

### 4.4 Реальное iOS-устройство
1. Подключите iPhone к Mac через USB.
2. В Xcode выберите `Window → Devices and Simulators`.
3. Убедитесь, что устройство доверило компьютеру (появится запрос на экране iPhone).
4. Для запуска WebDriverAgent (Appium) на реальном устройстве нужен аккаунт Apple Developer и подписанный профиль.

## 5. Appium — тесты на реальных устройствах

Репозиторий содержит готовые capabilities в `Appium_Capabilities.md` (шаблон, код не добавлен, чтобы не хранить «мёртвый» код без фермы устройств).

### 5.1 Установка Appium
```bash
npm install -g appium
appium driver install uiautomator2   # Android
appium driver install xcuitest       # iOS
appium server                        # старт сервера (по умолчанию http://localhost:4723)
```

### 5.2 Capabilities — примеры

Android (реальное устройство):
```json
{
  "platformName": "Android",
  "automationName": "UiAutomator2",
  "deviceName": "Pixel 7",
  "udid": "<device-udid>",
  "browserName": "Chrome"
}
```

iOS (реальное устройство, Safari):
```json
{
  "platformName": "iOS",
  "automationName": "XCUITest",
  "deviceName": "iPhone 12",
  "udid": "<device-udid>",
  "browserName": "Safari"
}
```

### 5.3 Почему в репозитории пока только эмуляция
Playwright-эмуляция работает в Chromium — это быстро и стабильно в публичном CI, но **не является настоящим Safari/iOS**. Для проверки WebKit, Face ID, жестов с инерцией, прерываний (звонок, уведомление) и реальной сети нужны физические устройства + Appium + self-hosted runner.

## 6. TestFlight — распространение iOS-сборок тестировщикам

TestFlight — это платформа Apple для бета-тестирования iOS/iPadOS-приложений перед релизом в App Store.

### 6.1 Что нужно
- Аккаунт Apple Developer (оплачиваемый).
- Приложение создано в App Store Connect (https://appstoreconnect.apple.com).
- Xcode для архивации и загрузки сборки.

### 6.2 Как залить сборку в TestFlight
1. В Xcode выберите Generic iOS Device (или Any iOS Device) как цель.
2. `Product → Archive` — создаёт `.xcarchive`.
3. Откройте Organizer (`Window → Organizer`), выберите архив, нажмите `Distribute App`.
4. Выберите `App Store Connect`, следуйте мастеру загрузки.
5. Сборка пройдет проверку (processing) — обычно 10–30 минут.

### 6.3 Как добавить тестировщиков
1. App Store Connect → `TestFlight` → `Internal Testing` (до 25 пользователей с доступом к ASC) или `External Testing` (до 10 000, требует ревью Apple).
2. Добавьте адреса электронной почты.
3. Тестировщики получают приглашение по email → устанавливают приложение TestFlight из App Store → принимают приглашение.

### 6.4 Что проверять через TestFlight
- Установка и обновление приложения по воздуху (OTA).
- Поведение на реальных устройствах с разными версиями iOS.
- Push-уведомления, доступ к камере/геолокации (права запрашиваются реально).
- Запуск в фоне, выгрузка из памяти, переключение сетей.

## 7. Структура прогонов в репозитории (справка для возврата)

```
12_Mobile_Testing/
├── test_mobile.py              # 8 тестов × 4 профиля (parametrized fixtures)
├── conftest.py                 # фикстура mobile_page → (page, profile)
├── generate_mobile_data.py     # 5 профилей устройств, 5 сетей, 4 локали (seed=42)
├── Mobile_Test_Plan.md         # стратегия эмуляция vs реальные устройства, матрица
├── Mobile_Checklist.md         # чек-лист M-01…M-26 со статусами
├── Appium_Capabilities.md      # шаблоны capabilities для реальных Android/iOS
├── pytest.ini                  # маркеры mobile, known_bug
├── artifacts/
│   ├── mobile-test-data.json   # сгенерированные профили
│   ├── mobile-first-run.log    # первый прогон (4 failed / 20 passed / 8 xfailed)
│   └── mobile-run.log          # итоговый (20 passed / 12 xfailed)
```

### Пояснение к xfail
Три теста на размер тач-целей помечены `@pytest.mark.xfail(strict=True)` с причиной `BUG-010`. Пока баг открыт — тесты «зелёные» (expected failure). Как только тач-цели станут ≥ 44×44 px, pytest выдаст `XPASS (strict)` — сигнал снять `xfail`. Подробнее — раздел «Если BUG-010 исправлен» в `README.md`.

## 8. CI для мобильных тестов

В `.github/workflows/automation-ci.yml` джоб `mobile-tests`:
1. Ставит Python + Playwright + Chromium.
2. Генерирует профили (`generate_mobile_data.py`).
3. Запускает `python -m pytest` в `12_Mobile_Testing`.
4. Загружает артефакт `mobile-results` (`12_Mobile_Testing/artifacts/`).

Реальные устройства (Android Studio/Xcode/Appium) в публичном CI не используются — нужен self-hosted runner с подключёнными девайсами.

## 9. Чек-лист «вернуться через месяц и всё вспомнить»

- [ ] Запустить эмуляцию: `pip install -r 05_Automation/requirements.txt && playwright install chromium && cd 12_Mobile_Testing && python generate_mobile_data.py && python -m pytest`
- [ ] Посмотреть логи: `artifacts/mobile-run.log`
- [ ] Вспомнить профили: `artifacts/mobile-test-data.json` (5 устройств, iOS/Android)
- [ ] Вспомнить дефекты: BUG-010 (тач-цели < 44 px), BUG-007 (закрыт как Not a Bug)
- [ ] Для реальных Android: Android Studio → SDK Platform-Tools → `adb devices`
- [ ] Для реальных iOS: Xcode → Devices and Simulators → доверие устройства
- [ ] Для Appium: `appium driver install uiautomator2 | xcuitest`, capabilities из `Appium_Capabilities.md`
- [ ] Для TestFlight: Xcode Archive → Distribute App → App Store Connect → TestFlight → добавить тестировщиков по email

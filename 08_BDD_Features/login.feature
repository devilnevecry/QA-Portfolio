Feature: Авторизация пользователя
  Как посетитель магазина
  Я хочу войти в систему
  Чтобы получить доступ к каталогу и оформлению заказа

  Rule: Вход с валидными данными

    Scenario: Успешный вход
      Given я открываю страницу логина
      When я ввожу логин "standard_user" и пароль "secret_sauce"
      And нажимаю кнопку "Login"
      Then я попадаю на страницу каталога
      And вижу заголовок "Products"

  Rule: Невалидные данные

    Scenario Outline: Ошибка валидации формы входа
      Given я открываю страницу логина
      When я ввожу логин "<username>" и пароль "<password>"
      And нажимаю кнопку "Login"
      Then я вижу сообщение "<error>"
      And остаюсь на странице логина

      Examples:
        | username      | password      | error                                                             |
        |               | secret_sauce  | Epic sadface: Username is required                                |
        | standard_user |               | Epic sadface: Password is required                                |
        | standard_user | wrong_pass    | Username and password do not match any user in this service        |
        | locked_out_user | secret_sauce | Sorry, this user has been locked out.                            |

    Scenario: Регистр пароля имеет значение
      Given я открываю страницу логина
      When я ввожу логин "standard_user" и пароль "SECRET_SAUCE"
      And нажимаю кнопку "Login"
      Then я вижу сообщение об несовпадении логина и пароля

  Rule: Завершение сессии

    Scenario: Выход из системы
      Given я авторизован как "standard_user"
      When я открываю меню и выбираю "Logout"
      Then я попадаю на страницу логина
      And кнопка "Назад" браузера не возвращает меня в каталог

Feature: Оформление заказа
  Как покупатель с товарами в корзине
  Я хочу оформить заказ
  И получить подтверждение с корректной суммой

  Background:
    Given я авторизован как "standard_user"
    And в корзине находится товар "Sauce Labs Backpack" стоимостью $29.99

  Rule: Успешное оформление

    Scenario: Полный цикл оформления
      When я открываю корзину и нажимаю "Checkout"
      And заполняю имя "Ivan", фамилию "Petrov" и индекс "101000"
      And нажимаю "Continue"
      Then я вижу обзор заказа с тем же товаром
      When я нажимаю "Finish"
      Then я вижу сообщение "Thank you for your order!"

    Scenario Outline: Расчёт итоговой суммы
      When я перехожу к обзору заказа
      Then сумма товаров равна "<subtotal>"
      And налог 8% равен "<tax>"
      And итог равен "<total>"

      Examples:
        | subtotal | tax  | total |
        | $29.99   | $2.40| $32.39|

  Rule: Валидация формы

    Scenario Outline: Обязательные поля
      When я открываю первый шаг оформления
      And я оставляю поле "<field>" пустым
      And нажимаю "Continue"
      Then я вижу ошибку "<error>"

      Examples:
        | field      | error                            |
        | First Name | Error: First Name is required    |
        | Last Name  | Error: Last Name is required     |
        | Postal Code| Error: Postal Code is required   |

    @known-bug
    Scenario: Почтовый индекс принимает буквы
      When я заполняю форму с индексом "abc"
      And нажимаю "Continue"
      Then я ожидаю ошибку валидации индекса
      # Фактически: форма принимает значение и продолжает оформление.
      # См. BUG-006 в 02_Bug_Reports/Bug_Reports.md

  Rule: Отмена

    Scenario: Возврат в корзину
      When я открываю первый шаг оформления
      And нажимаю "Cancel"
      Then я возвращаюсь в корзину
      And товар остаётся в корзине

Feature: Корзина товаров
  Как авторизованный покупатель
  Я хочу управлять корзиной
  Чтобы собрать заказ перед оформлением

  Background:
    Given я авторизован как "standard_user"
    And я нахожусь в каталоге товаров

  Rule: Добавление и удаление

    Scenario: Добавление товара обновляет счётчик
      When я добавляю в корзину товар "Sauce Labs Backpack"
      Then счётчик корзины показывает "1"
      And кнопка товара меняется на "Remove"

    Scenario: Удаление товара из корзины
      Given в корзине находятся товары "Sauce Labs Backpack" и "Sauce Labs Bike Light"
      When я открываю корзину
      And удаляю товар "Sauce Labs Backpack"
      Then в корзине остаётся только "Sauce Labs Bike Light"
      And счётчик корзины показывает "1"

    Scenario: Пустая корзина
      When я открываю корзину без товаров
      Then список позиций пуст

  Rule: Навигация

    Scenario: Продолжение покупок сохраняет корзину
      Given в корзине есть товар "Sauce Labs Backpack"
      When я открываю корзину
      And нажимаю "Continue Shopping"
      Then я возвращаюсь в каталог
      And товар остаётся в корзине

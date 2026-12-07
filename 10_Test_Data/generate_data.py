"""Генератор тестовых данных для ручных и автоматизированных проверок.

Использует только stdlib, поэтому запускается без внешних зависимостей.
Fixed seed гарантирует воспроизводимость: один и тот же набор данных можно
получить повторно и сослаться на него в баг-репорте.

Запуск:
    python generate_data.py
"""

import json
import random
import string
from pathlib import Path

ARTIFACTS = Path(__file__).parent / "artifacts"
FIRST_NAMES = ["Ivan", "Anna", "Petr", "Maria", "Nikita", "Olga", "Alex", "Elena"]
LAST_NAMES = [
    "Petrov",
    "Smith",
    "Ivanov",
    "Volkova",
    "Orlov",
    "Smirnova",
    "Brown",
    "Jones",
]
PRODUCTS = [
    "Backpack",
    "Bike Light",
    "T-Shirt",
    "Fleece Jacket",
    "Onesie",
    "Mouse",
    "Cable",
    "Lamp",
]


def random_string(length: int = 8) -> str:
    alphabet = string.ascii_lowercase + string.digits
    return "".join(random.choices(alphabet, k=length))


def make_customers(count: int = 10) -> list[dict]:
    customers = []
    for index in range(1, count + 1):
        first = FIRST_NAMES[index % len(FIRST_NAMES)]
        last = LAST_NAMES[index % len(LAST_NAMES)]
        customers.append(
            {
                "id": index,
                "email": f"{first.lower()}.{last.lower()}{index}@example.test",
                "full_name": f"{first} {last}",
                "phone": f"+7900{index:07d}" if index % 4 else None,
                "is_blocked": index == 7,
                "registered_at": f"2026-01-{index:02d}T10:00:00Z",
            }
        )
    return customers


def make_products(count: int = 10) -> list[dict]:
    products = []
    for index in range(1, count + 1):
        name = PRODUCTS[index % len(PRODUCTS)]
        products.append(
            {
                "id": index,
                "sku": f"TG-{index:04d}",
                "name": f"Test {name}",
                "price": round(random.uniform(1, 100), 2),
                "stock_qty": 0 if index == 3 else random.randint(1, 50),
                "is_active": index != 10,
            }
        )
    return products


def make_bookings(count: int = 5) -> list[dict]:
    bookings = []
    for index in range(count):
        bookings.append(
            {
                "firstname": FIRST_NAMES[index],
                "lastname": LAST_NAMES[index],
                "totalprice": random.randint(50, 500),
                "depositpaid": bool(index % 2),
                "bookingdates": {
                    "checkin": f"2026-02-{index + 1:02d}",
                    "checkout": f"2026-02-{index + 6:02d}",
                },
                "additionalneeds": "Breakfast" if index % 2 else None,
            }
        )
    return bookings


def to_sql(customers: list[dict], products: list[dict]) -> str:
    lines = ["-- Сгенерировано generate_data.py (seed=42), 30.11.2026", ""]
    for customer in customers:
        phone = "NULL" if customer["phone"] is None else f"'{customer['phone']}'"
        lines.append(
            "INSERT INTO customers (id, email, full_name, phone, is_blocked, registered_at) VALUES "
            f"({customer['id']}, '{customer['email']}', '{customer['full_name']}', {phone}, "
            f"{int(customer['is_blocked'])}, '{customer['registered_at'][:19]}');"
        )
    lines.append("")
    for product in products:
        lines.append(
            "INSERT INTO products (id, sku, name, price, stock_qty, is_active) VALUES "
            f"({product['id']}, '{product['sku']}', '{product['name']}', {product['price']}, "
            f"{product['stock_qty']}, {int(product['is_active'])});"
        )
    return "\n".join(lines) + "\n"


def main() -> None:
    random.seed(42)
    ARTIFACTS.mkdir(exist_ok=True)

    customers = make_customers()
    products = make_products()
    bookings = make_bookings()

    (ARTIFACTS / "generated-data.json").write_text(
        json.dumps(
            {"customers": customers, "products": products, "bookings": bookings},
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    (ARTIFACTS / "generated-inserts.sql").write_text(
        to_sql(customers, products), encoding="utf-8"
    )

    print(
        f"customers: {len(customers)}, products: {len(products)}, bookings: {len(bookings)}"
    )
    print(
        f" клиентов с NULL в phone: {sum(1 for c in customers if c['phone'] is None)}"
    )
    print(f" товаров с stock=0: {sum(1 for p in products if p['stock_qty'] == 0)}")
    print(
        f" броней с additionalneeds: {sum(1 for b in bookings if b['additionalneeds'])}"
    )


if __name__ == "__main__":
    main()

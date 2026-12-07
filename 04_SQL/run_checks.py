"""Локальный прогон SQL-проверок на SQLite.

Схема в schema.sql написана под MySQL, поэтому здесь делается минимальная
адаптация синтаксиса (ENUM/AUTO_INCREMENT/TINYINT/UNIQUE KEY), после чего
выполняются все запросы из Queries.sql и печатаются реальные результаты.

Запуск:
    python run_checks.py > artifacts/query-results.log
"""

import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).parent


def strip_comments(sql: str) -> str:
    return "\n".join(
        line for line in sql.splitlines() if not line.lstrip().startswith("--")
    )


def statements(sql: str) -> list[str]:
    return [part.strip() for part in strip_comments(sql).split(";") if part.strip()]


def adapt_for_sqlite(schema: str) -> str:
    schema = schema.replace(
        "INT PRIMARY KEY AUTO_INCREMENT", "INTEGER PRIMARY KEY AUTOINCREMENT"
    )
    schema = schema.replace("TINYINT(1)", "INTEGER")
    schema = re.sub(r"ENUM\([^)]*\)", "TEXT", schema)
    schema = re.sub(r"UNIQUE KEY \w+ \(([^)]*)\)", r"UNIQUE (\1)", schema)
    return schema


def main() -> None:
    connection = sqlite3.connect(":memory:")

    for statement in statements(
        adapt_for_sqlite((ROOT / "schema.sql").read_text(encoding="utf-8"))
    ):
        connection.execute(statement)
    print("schema.sql: таблицы созданы, тестовые данные загружены\n")

    total = 0
    for index, query in enumerate(
        statements((ROOT / "Queries.sql").read_text(encoding="utf-8")), start=1
    ):
        total += 1
        short_sql = " ".join(query.split())
        print(f"--- query {index:02d} ---")
        print(short_sql[:180] + ("..." if len(short_sql) > 180 else ""))
        try:
            cursor = connection.execute(query)
            columns = (
                [description[0] for description in cursor.description]
                if cursor.description
                else []
            )
            rows = cursor.fetchall()
            print(f"columns: {columns}")
            print(f"rows: {len(rows)}")
            for row in rows[:12]:
                print("  ", row)
            if len(rows) > 12:
                print(f"   ... ещё {len(rows) - 12} строк(и)")
        except Exception as error:  # noqa: BLE001 — сообщаем о проблеме и продолжаем
            print(f"ERROR: {error}")
        print()

    print(f"Выполнено запросов: {total}")
    connection.close()


if __name__ == "__main__":
    main()

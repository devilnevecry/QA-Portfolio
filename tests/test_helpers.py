"""Тесты скриптов-помощников: SQL-проверки, генератор данных, дашборд.

Запуск:
    python -m pytest tests/
"""

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load module {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


run_checks = load_module("run_checks", ROOT / "04_SQL" / "run_checks.py")
generate_data = load_module("generate_data", ROOT / "10_Test_Data" / "generate_data.py")
generate_dashboard = load_module(
    "generate_dashboard", ROOT / "Reports" / "generate_dashboard.py"
)


def test_run_checks_executes_all_queries_without_errors(capsys):
    """Прогон всех 26 SQL-запросов не падает и не печатает ERROR:."""
    run_checks.main()
    out = capsys.readouterr().out
    assert "Выполнено запросов: 26" in out
    assert "ERROR:" not in out


def test_generate_data_deterministic_at_seed_42():
    """При seed=42 генератор выдаёт идентичные данные на повторных прогонах."""

    def build():
        generate_data.random.seed(42)
        return (
            generate_data.make_customers(),
            generate_data.make_products(),
            generate_data.make_bookings(),
        )

    assert build() == build()


def test_generate_data_counts():
    """Ожидаемое число сущностей: 10 клиентов, 10 товаров, 5 броней."""
    generate_data.random.seed(42)
    customers = generate_data.make_customers()
    products = generate_data.make_products()
    bookings = generate_data.make_bookings()
    assert len(customers) == 10
    assert len(products) == 10
    assert len(bookings) == 5


def test_generate_dashboard_collect_returns_metrics():
    """Дашборд собирает метрики из реальных логов без падений."""
    data = generate_dashboard.collect()
    expected = {"ui", "api", "sql", "mobile", "load", "a11y", "bugs", "screenshots"}
    assert expected.issubset(data)
    assert isinstance(data["screenshots"], list)
    assert data["sql"]["queries"].isdigit()

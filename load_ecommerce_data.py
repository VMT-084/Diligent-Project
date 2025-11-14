import sqlite3
from pathlib import Path
from typing import Callable, Dict, List, Tuple

import pandas as pd


DATABASE_PATH = Path("ecommerce_synthetic.db")

FileSpec = Dict[str, object]


def load_table(conn: sqlite3.Connection, spec: FileSpec) -> Tuple[str, bool, str]:
    table = spec["table"]  # type: ignore[index]
    file_path: Path = spec["path"]  # type: ignore[index]
    loader: Callable[[Path], pd.DataFrame] = spec["loader"]  # type: ignore[index]

    try:
        df = loader(file_path)
        df.to_sql(table, conn, if_exists="replace", index=False)
        return table, True, f"Loaded from {file_path.name}"
    except FileNotFoundError:
        return table, False, f"Missing file: {file_path}"
    except (ValueError, pd.errors.ParserError) as exc:
        return table, False, f"Failed parsing {file_path.name}: {exc}"
    except Exception as exc:  # pylint: disable=broad-except
        return table, False, f"Unexpected error for {file_path.name}: {exc}"


def read_csv_file(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def read_json_file(path: Path) -> pd.DataFrame:
    return pd.read_json(path)


def main() -> None:
    file_specs: List[FileSpec] = [
        {"path": Path("customers.csv"), "table": "Customers", "loader": read_csv_file},
        {"path": Path("products.csv"), "table": "Products", "loader": read_csv_file},
        {"path": Path("orders.csv"), "table": "Orders", "loader": read_csv_file},
        {"path": Path("order_details.json"), "table": "OrderDetails", "loader": read_json_file},
        {"path": Path("reviews.csv"), "table": "Reviews", "loader": read_csv_file},
    ]

    conn = sqlite3.connect(DATABASE_PATH)
    results = []
    try:
        for spec in file_specs:
            results.append(load_table(conn, spec))
    finally:
        conn.close()

    success_tables = [table for table, success, _ in results if success]
    failed_tables = [(table, msg) for table, success, msg in results if not success]

    if success_tables:
        print(f"Loaded tables: {', '.join(success_tables)}")
    if failed_tables:
        for table, message in failed_tables:
            print(f"[ERROR] {table}: {message}")
    else:
        print("All tables loaded successfully into ecommerce_synthetic.db")


if __name__ == "__main__":
    main()


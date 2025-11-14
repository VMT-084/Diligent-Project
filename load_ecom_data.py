import sqlite3
from pathlib import Path
from typing import Callable, Dict, List, Tuple

import pandas as pd

DATABASE_PATH = Path("ecom_data.db")

FileSpec = Dict[str, object]


def read_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def read_json(path: Path) -> pd.DataFrame:
    return pd.read_json(path)


def load_table(conn: sqlite3.Connection, spec: FileSpec) -> Tuple[str, bool, str]:
    table: str = spec["table"]  # type: ignore[index]
    path: Path = spec["path"]  # type: ignore[index]
    loader: Callable[[Path], pd.DataFrame] = spec["loader"]  # type: ignore[index]

    try:
        df = loader(path)
        df.to_sql(table, conn, if_exists="replace", index=False)
        return table, True, f"Loaded {path.name}"
    except FileNotFoundError:
        return table, False, f"Missing file: {path}"
    except (ValueError, pd.errors.ParserError) as exc:
        return table, False, f"Parsing error for {path.name}: {exc}"
    except Exception as exc:  # pylint: disable=broad-except
        return table, False, f"Unexpected error for {path.name}: {exc}"


def main() -> None:
    file_specs: List[FileSpec] = [
        {"path": Path("customers.csv"), "table": "Customers", "loader": read_csv},
        {"path": Path("products.csv"), "table": "Products", "loader": read_csv},
        {"path": Path("orders.csv"), "table": "Orders", "loader": read_csv},
        {"path": Path("order_details.json"), "table": "OrderDetails", "loader": read_json},
        {"path": Path("reviews.csv"), "table": "Reviews", "loader": read_csv},
    ]

    conn = sqlite3.connect(DATABASE_PATH)
    results = []
    try:
        for spec in file_specs:
            results.append(load_table(conn, spec))
    finally:
        conn.close()

    loaded = [table for table, success, _ in results if success]
    failed = [(table, msg) for table, success, msg in results if not success]

    if loaded:
        print(f"Successfully loaded tables: {', '.join(loaded)}")
    if failed:
        for table, message in failed:
            print(f"[ERROR] {table}: {message}")
    else:
        print("All tables loaded into ecom_data.db")


if __name__ == "__main__":
    main()


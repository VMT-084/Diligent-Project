import json
import random
from pathlib import Path
from typing import List

import pandas as pd

ORDERS_FILE = Path("orders.csv")
PRODUCTS_FILE = Path("products.csv")
OUTPUT_FILE = Path("order_details.json")
NUM_RECORDS = 300


def load_ids(path: Path, column: str) -> List[str]:
    df = pd.read_csv(path)
    return df[column].tolist()


def main() -> None:
    orders = load_ids(ORDERS_FILE, "order_id")
    products = load_ids(PRODUCTS_FILE, "product_id")

    if not orders or not products:
        raise ValueError("Orders or products list is empty.")

    data = []
    random.seed(2025)
    for _ in range(NUM_RECORDS):
        product_id = random.choice(products)
        quantity = random.randint(1, 5)
        item_price = round(random.uniform(5.0, 500.0), 2)
        data.append(
            {
                "Order_ID": random.choice(orders),
                "Product_ID": product_id,
                "Quantity": quantity,
                "Item_Price": item_price,
            }
        )

    with OUTPUT_FILE.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print(f"Wrote {NUM_RECORDS} order detail records to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()


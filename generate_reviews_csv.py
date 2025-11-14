import csv
import random
from pathlib import Path
from typing import List

import pandas as pd
from faker import Faker

CUSTOMERS_FILE = Path("customers.csv")
PRODUCTS_FILE = Path("products.csv")
OUTPUT_FILE = Path("reviews.csv")
NUM_REVIEWS = 150


def load_ids(path: Path, column: str) -> List[str]:
    df = pd.read_csv(path)
    return df[column].tolist()


def main() -> None:
    faker = Faker("en_US")
    random.seed(2025)
    Faker.seed(2025)

    customer_ids = load_ids(CUSTOMERS_FILE, "customer_id")
    product_ids = load_ids(PRODUCTS_FILE, "product_id")

    if not customer_ids or not product_ids:
        raise ValueError("Customers or products list is empty.")

    fieldnames = ["Review_ID", "Customer_ID", "Product_ID", "Rating", "Review_Text"]

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for idx in range(1, NUM_REVIEWS + 1):
            writer.writerow(
                {
                    "Review_ID": f"REV{idx:04d}",
                    "Customer_ID": random.choice(customer_ids),
                    "Product_ID": random.choice(product_ids),
                    "Rating": random.randint(1, 5),
                    "Review_Text": faker.sentence(nb_words=16),
                }
            )

    print(f"Wrote {NUM_REVIEWS} reviews to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()


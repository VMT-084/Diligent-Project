import csv
import random
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict

from faker import Faker


OUTPUT_DIR = Path(".")
NUM_CUSTOMERS = 100
NUM_PRODUCTS = 100
NUM_ORDERS = 100
NUM_ORDER_ITEMS = 100
NUM_CATEGORIES = 100


def rounded(value: float) -> float:
    return round(value + 1e-9, 2)


def write_csv(filename: str, fieldnames: List[str], rows: List[Dict]) -> None:
    path = OUTPUT_DIR / filename
    with path.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    faker = Faker("en_US")
    Faker.seed(2025)
    random.seed(2025)

    categories = []
    faker.unique.clear()
    for idx in range(1, NUM_CATEGORIES + 1):
        categories.append(
            {
                "category_id": f"CAT{idx:04d}",
                "name": faker.unique.word().title(),
                "description": faker.sentence(nb_words=10),
            }
        )

    products = []
    for idx in range(1, NUM_PRODUCTS + 1):
        price = rounded(random.uniform(5, 500))
        products.append(
            {
                "product_id": f"PRD{idx:04d}",
                "name": faker.catch_phrase(),
                "description": faker.text(max_nb_chars=120),
                "price": price,
                "stock_quantity": random.randint(10, 1000),
                "category_id": random.choice(categories)["category_id"],
            }
        )

    customers = []
    for idx in range(1, NUM_CUSTOMERS + 1):
        customers.append(
            {
                "customer_id": f"CUS{idx:04d}",
                "first_name": faker.first_name(),
                "last_name": faker.last_name(),
                "email": faker.unique.email(),
                "phone": faker.phone_number(),
                "address": faker.street_address(),
                "city": faker.city(),
                "state": faker.state_abbr(),
                "postal_code": faker.postcode(),
                "country": faker.country(),
                "created_at": faker.date_time_between(start_date="-2y", end_date="now").isoformat(),
            }
        )

    orders = []
    order_items = []
    status_choices = ["pending", "processing", "shipped", "delivered", "cancelled"]
    base_datetime = datetime.now()

    for idx in range(1, NUM_ORDERS + 1):
        customer = random.choice(customers)
        order_date = base_datetime - timedelta(days=random.randint(0, 365), minutes=random.randint(0, 1440))
        product = random.choice(products)
        quantity = random.randint(1, 5)
        unit_price = product["price"]
        line_total = rounded(unit_price * quantity)

        orders.append(
            {
                "order_id": f"ORD{idx:04d}",
                "customer_id": customer["customer_id"],
                "order_date": order_date.isoformat(timespec="seconds"),
                "status": random.choice(status_choices),
                "total_amount": line_total,
                "shipping_address": faker.street_address(),
                "shipping_city": faker.city(),
                "shipping_state": faker.state_abbr(),
                "shipping_postal_code": faker.postcode(),
                "shipping_country": faker.country(),
            }
        )

        order_items.append(
            {
                "order_item_id": f"OIT{idx:04d}",
                "order_id": f"ORD{idx:04d}",
                "product_id": product["product_id"],
                "quantity": quantity,
                "unit_price": unit_price,
                "line_total": line_total,
            }
        )

    write_csv(
        "categories.csv",
        ["category_id", "name", "description"],
        categories,
    )
    write_csv(
        "products.csv",
        ["product_id", "name", "description", "price", "stock_quantity", "category_id"],
        products,
    )
    write_csv(
        "customers.csv",
        [
            "customer_id",
            "first_name",
            "last_name",
            "email",
            "phone",
            "address",
            "city",
            "state",
            "postal_code",
            "country",
            "created_at",
        ],
        customers,
    )
    write_csv(
        "orders.csv",
        [
            "order_id",
            "customer_id",
            "order_date",
            "status",
            "total_amount",
            "shipping_address",
            "shipping_city",
            "shipping_state",
            "shipping_postal_code",
            "shipping_country",
        ],
        orders,
    )
    write_csv(
        "order_items.csv",
        ["order_item_id", "order_id", "product_id", "quantity", "unit_price", "line_total"],
        order_items,
    )


if __name__ == "__main__":
    main()


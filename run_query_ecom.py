import sqlite3

QUERY = """
WITH order_totals AS (
    SELECT o.order_id, o.customer_id, SUM(oi.line_total) AS order_total
    FROM Orders o
    JOIN OrderDetails oi ON oi.order_id = o.order_id
    GROUP BY o.order_id, o.customer_id
),
max_order AS (
    SELECT order_id, customer_id
    FROM order_totals
    ORDER BY order_total DESC
    LIMIT 1
)
SELECT c.first_name || ' ' || c.last_name AS customer_name,
       p.name AS product_name
FROM max_order mo
JOIN Customers c ON c.customer_id = mo.customer_id
JOIN OrderDetails oi ON oi.order_id = mo.order_id
JOIN Products p ON p.product_id = oi.product_id;
"""


def main() -> None:
    conn = sqlite3.connect("ecom_data.db")
    try:
        rows = conn.execute(QUERY).fetchall()
    finally:
        conn.close()

    if not rows:
        print("No results returned")
        return

    for customer, product in rows:
        print(f"Customer: {customer} | Product: {product}")


if __name__ == "__main__":
    main()


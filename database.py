
import os
import psycopg
from psycopg.rows import tuple_row


# 1. Create PostgreSQL database connection
def get_db_connection():
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise RuntimeError("DATABASE_URL is not configured")

    return psycopg.connect(
        database_url,
        row_factory=tuple_row
    )


# 2. Create orders table
def create_orders_table():
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id SERIAL PRIMARY KEY,
                customer_name TEXT,
                customer_email TEXT,
                customer_phone TEXT,
                customer_address TEXT,
                total REAL
            )
        """)


# 3. Create order_items table
def create_order_items_table():
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS order_items (
                id SERIAL PRIMARY KEY,
                order_id INTEGER REFERENCES orders(id),
                product_name TEXT,
                price REAL,
                quantity INTEGER,
                subtotal REAL
            )
        """)


# 4. Save customer order details
def save_order(
    customer_name,
    customer_email,
    customer_phone,
    customer_address,
    total
):
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO orders
                (customer_name, customer_email, customer_phone,
                 customer_address, total)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING id
            """, (
                customer_name,
                customer_email,
                customer_phone,
                customer_address,
                total
            ))

            order_id = cursor.fetchone()[0]

    return order_id


# 5. Save ordered products
def save_order_items(order_id, cart):
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            for item in cart:
                subtotal = item["price"] * item["quantity"]

                cursor.execute("""
                    INSERT INTO order_items
                    (order_id, product_name, price, quantity, subtotal)
                    VALUES (%s, %s, %s, %s, %s)
                """, (
                    order_id,
                    item["name"],
                    item["price"],
                    item["quantity"],
                    subtotal
                ))


# 6. Create tables when running this file directly
if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()

    create_orders_table()
    create_order_items_table()

    print("PostgreSQL tables created successfully!")

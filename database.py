
import sqlite3


# 1. Create database connection
def get_db_connection():
    connection = sqlite3.connect("daily_brew.db")
    return connection


# 2. Create orders table
def create_orders_table():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            customer_email TEXT,
            customer_phone TEXT,
            customer_address TEXT,
            total REAL
        )
    """)

    connection.commit()
    connection.close()


# 3. Create order_items table
def create_order_items_table():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            product_name TEXT,
            price REAL,
            quantity INTEGER,
            subtotal REAL,
            FOREIGN KEY (order_id) REFERENCES orders(id)
        )
    """)

    connection.commit()
    connection.close()


# 4. Save customer order details
def save_order(customer_name, customer_email,
               customer_phone, customer_address, total):

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO orders
        (customer_name, customer_email, customer_phone,
         customer_address, total)
        VALUES (?, ?, ?, ?, ?)
    """, (
        customer_name,
        customer_email,
        customer_phone,
        customer_address,
        total
    ))

    order_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return order_id


# 5. Save ordered products
def save_order_items(order_id, cart):

    connection = get_db_connection()
    cursor = connection.cursor()

    for item in cart:
        subtotal = item["price"] * item["quantity"]

        cursor.execute("""
            INSERT INTO order_items
            (order_id, product_name, price, quantity, subtotal)
            VALUES (?, ?, ?, ?, ?)
        """, (
            order_id,
            item["name"],
            item["price"],
            item["quantity"],
            subtotal
        ))

    connection.commit()
    connection.close()


# 6. Create tables when running this file directly
if __name__ == "__main__":
    create_orders_table()
    create_order_items_table()

    print("Database tables created successfully!")

import os
from dotenv import load_dotenv
from werkzeug.security import check_password_hash
from flask import session, redirect, url_for
import sqlite3
import json

from flask import Flask, render_template, request

from database import (
    create_orders_table,
    create_order_items_table,
    save_order,
    save_order_items
)


# Create our Flask application
app = Flask(__name__)
load_dotenv()
app.secret_key = os.getenv("SECRET_KEY")


# Create database tables
create_orders_table()
create_order_items_table()


# Our actual product prices
menu_prices = {
    "Cappuccino": 180,
    "Butter Croissant": 120,
    "Chocolate Cake": 200,
    "Iced Latte": 160
}


# Home page route
@app.route("/")
def home():
    return render_template("index.html")


# Place order route
@app.route("/place-order", methods=["POST"])
def place_order():

    # Get customer details
    customer_name = request.form["customer_name"]
    customer_email = request.form["customer_email"]
    customer_phone = request.form["customer_phone"]
    customer_address = request.form["customer_address"]

    # Get cart data
    cart_data = request.form["cart_data"]

    # Convert JSON into Python data
    cart = json.loads(cart_data)

    # Check whether cart is empty
    if not cart:
        return render_template(
            "index.html",
            error_message="Your cart is empty! Please add some products.",
            customer_name=customer_name,
            customer_email=customer_email,
            customer_phone=customer_phone,
            customer_address=customer_address,
            scroll_to_checkout=True
        )

    # Calculate total and verify products
    total = 0
    verified_cart = []

    for item in cart:

        product_name = item["name"]
        quantity = item["quantity"]

        if (
            product_name in menu_prices
            and type(quantity) is int
            and quantity > 0
        ):

            actual_price = menu_prices[product_name]
            subtotal = actual_price * quantity

            total += subtotal

            verified_cart.append({
                "name": product_name,
                "price": actual_price,
                "quantity": quantity
            })

        else:
            return render_template(
                "index.html",
                error_message="Invalid product or quantity!",
                customer_name=customer_name,
                customer_email=customer_email,
                customer_phone=customer_phone,
                customer_address=customer_address,
                scroll_to_checkout=True
            )

    # Save customer details in database
    order_id = save_order(
        customer_name,
        customer_email,
        customer_phone,
        customer_address,
        total
    )

    # Save ordered products in database
    save_order_items(order_id, verified_cart)

    # Show order confirmation page
    return render_template(
        "order_success.html",
        customer_name=customer_name,
        cart=verified_cart,
        total=total
    )


@app.route("/orders")
def view_orders():

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    connection = sqlite3.connect("daily_brew.db")
    cursor = connection.cursor()

    # Get all customer orders
    cursor.execute("SELECT * FROM orders")
    orders = cursor.fetchall()

    # Get products for each order
    order_details = []

    for order in orders:

        order_id = order[0]

        cursor.execute(
            "SELECT * FROM order_items WHERE order_id = ?",
            (order_id,)
        )

        items = cursor.fetchall()

        order_details.append({
            "order": order,
            "items": items
        })

    connection.close()

    return render_template(
        "orders.html",
        order_details=order_details
    )

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if (
            username == os.getenv("ADMIN_USERNAME")
            and check_password_hash(
                os.getenv("ADMIN_PASSWORD_HASH", ""),
                password
            )
        ):
            session["admin_logged_in"] = True
            return redirect(url_for("view_orders"))

        return render_template(
            "admin_login.html",
            error="Invalid username or password!"
        )

    return render_template("admin_login.html")


@app.route("/admin/logout")
def admin_logout():

    session.clear()

    return redirect(url_for("admin_login"))


# Run the Flask application
if __name__ == "__main__":
    app.run(debug=True)

import json
from flask import Flask, render_template, request

# Create our Flask application
app = Flask(__name__)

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

    # Calculate total
    total = 0
    verified_cart = []

    for item in cart:

        product_name = item["name"]
        quantity = item["quantity"]

        if product_name in menu_prices and type(quantity) is int and quantity > 0:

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
                customer_address=customer_address
            )

    # Show order confirmation page
    return render_template(
        "order_success.html",
        customer_name=customer_name,
        cart=verified_cart,
        total=total
    )

if __name__ == "__main__":
    app.run(debug=True)
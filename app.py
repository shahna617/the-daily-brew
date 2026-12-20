from flask import Flask, render_template, request

# Create our Flask application
app = Flask(__name__)

# Home page route
@app.route("/")
def home():
    return render_template("index.html")


# Place order route
@app.route("/place-order", methods=["POST"])
def place_order():

    customer_name = request.form["customer_name"]
    customer_email = request.form["customer_email"]
    customer_phone = request.form["customer_phone"]
    customer_address = request.form["customer_address"]

    return render_template(
        "order_success.html",
        customer_name=customer_name
    )


# Run the application
if __name__ == "__main__":
    app.run(debug=True)
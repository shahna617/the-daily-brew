
// ===================================
// THE DAILY BREW - SHOPPING CART
// ===================================

// 1. Create an empty cart
let cart = [];


// 2. Select Add to Cart buttons
const buttons = document.querySelectorAll(".add-to-cart");


// 3. Add products to cart
buttons.forEach(function(button) {

    button.addEventListener("click", function() {

        const name = button.dataset.name;
        const price = Number(button.dataset.price);

        // Check whether the product already exists
        const existingItem = cart.find(function(item) {
            return item.name === name;
        });

        if (existingItem) {

            existingItem.quantity++;

        } else {

            cart.push({
                name: name,
                price: price,
                quantity: 1
            });

        }

        // Clear old confirmation when a new item is added
        document.getElementById("order-message").innerHTML = "";

        displayCart();

    });

});


// 4. Increase or decrease product quantity
function changeQuantity(index, amount) {

    if (!cart[index]) return;

    cart[index].quantity += amount;

    // Remove product if quantity reaches zero
    if (cart[index].quantity <= 0) {
        cart.splice(index, 1);
    }

    displayCart();

}


// 5. Remove a product completely
function removeItem(index) {

    cart.splice(index, 1);

    displayCart();

}


// 6. Display cart products and calculate total
function displayCart() {

    const cartItems = document.getElementById("cart-items");
    const cartCount = document.getElementById("cart-count");
    const cartTotal = document.getElementById("cart-total");

    cartItems.innerHTML = "";

    let total = 0;
    let count = 0;

    if (cart.length === 0) {

        cartItems.textContent = "Your cart is empty.";

    }

    cart.forEach(function(item, index) {

        const itemElement = document.createElement("div");
        itemElement.classList.add("cart-item");

        itemElement.innerHTML = `
            <div class="cart-item-info">
                <strong>${item.name}</strong>
                <span>₹${item.price} each</span>
            </div>

            <div class="cart-item-controls">
                <button type="button" onclick="changeQuantity(${index}, -1)">−</button>

                <span>${item.quantity}</span>

                <button type="button" onclick="changeQuantity(${index}, 1)">+</button>

                <button type="button" class="remove-btn" onclick="removeItem(${index})">
                    Remove
                </button>
            </div>

            <strong class="item-subtotal">
                ₹${item.price * item.quantity}
            </strong>
        `;

        cartItems.appendChild(itemElement);

        total += item.price * item.quantity;
        count += item.quantity;

    });

    cartCount.innerText = count;
    cartTotal.innerText = total;

}


// 7. Checkout form
const checkoutForm = document.getElementById("checkout-form");

checkoutForm.addEventListener("submit", function(event) {

    event.preventDefault();

    // Prevent checkout with an empty cart
    if (cart.length === 0) {
        alert("Your cart is empty! Please add some products.");
        return;
    }

    // Get customer details
    const customerName = document.getElementById("customer-name").value.trim();
    const customerEmail = document.getElementById("customer-email").value.trim();
    const customerPhone = document.getElementById("customer-phone").value.trim();
    const customerAddress = document.getElementById("customer-address").value.trim();

    // Calculate order total
    let total = 0;

    cart.forEach(function(item) {
        total += item.price * item.quantity;
    });

    // Display order confirmation safely
    const orderMessage = document.getElementById("order-message");

    orderMessage.innerHTML = "";

    const heading = document.createElement("h2");
    heading.textContent = `Thank you, ${customerName}! ☕`;

    const message = document.createElement("p");
    message.textContent = "Your order has been received.";

    const email = document.createElement("p");
    email.textContent = `Email: ${customerEmail}`;

    const phone = document.createElement("p");
    phone.textContent = `Phone: ${customerPhone}`;

    const address = document.createElement("p");
    address.textContent = `Delivery Address: ${customerAddress}`;

    const amount = document.createElement("h3");
    amount.textContent = `Total Amount: ₹${total}`;

    const closing = document.createElement("p");
    closing.textContent = "We'll prepare your order with love!";

    orderMessage.append(
        heading,
        message,
        email,
        phone,
        address,
        amount,
        closing
    );

    // Empty the cart and reset the form
    cart = [];

    displayCart();

    checkoutForm.reset();

});

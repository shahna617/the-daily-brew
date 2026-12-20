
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

        // Clear old confirmation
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

    // Check whether cart is empty
    if (cart.length === 0) {

        // Stop form submission
        event.preventDefault();

        alert("Your cart is empty! Please add some products.");

        return;

    }

    // If cart has products, allow normal form submission.
    // Browser will send customer details to Flask.

});

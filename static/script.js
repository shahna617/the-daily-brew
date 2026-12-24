// The Daily Brew - Shopping Cart

// 1. Create an empty cart
let cart = [];


// 2. Select HTML elements
const addToCartButtons = document.querySelectorAll(".add-to-cart");

const cartItemsContainer = document.getElementById("cart-items");
const cartCount = document.getElementById("cart-count");
const cartTotal = document.getElementById("cart-total");

const checkoutForm = document.getElementById("checkout-form");
const cartDataInput = document.getElementById("cart-data");


// 3. Add products to the cart
addToCartButtons.forEach(function(button) {

    button.addEventListener("click", function() {

        const productName = button.dataset.name;
        const productPrice = Number(button.dataset.price);

        // Check whether the product already exists
        const existingProduct = cart.find(function(item) {
            return item.name === productName;
        });

        if (existingProduct) {

            existingProduct.quantity++;

        } else {

            cart.push({
                name: productName,
                price: productPrice,
                quantity: 1
            });

        }

        updateCart();

    });

});


// 4. Display the cart
function updateCart() {

    cartItemsContainer.innerHTML = "";

    let totalItems = 0;
    let totalPrice = 0;

    if (cart.length === 0) {

        cartItemsContainer.textContent = "Your cart is empty.";

    }

    cart.forEach(function(item, index) {

        totalItems += item.quantity;

        const subtotal = item.price * item.quantity;

        totalPrice += subtotal;

        // Create cart item container
        const cartItem = document.createElement("div");
        cartItem.className = "cart-item";

        // Product name
        const productName = document.createElement("span");
        productName.textContent = item.name;

        // Product price
        const productPrice = document.createElement("span");
        productPrice.textContent = "₹" + item.price;

        // Quantity controls
        const controls = document.createElement("div");
        controls.className = "cart-item-controls";

        // Decrease button
        const decreaseButton = document.createElement("button");
        decreaseButton.type = "button";
        decreaseButton.textContent = "-";

        decreaseButton.addEventListener("click", function() {

            item.quantity--;

            if (item.quantity <= 0) {
                cart.splice(index, 1);
            }

            updateCart();

        });

        // Quantity display
        const quantityDisplay = document.createElement("span");
        quantityDisplay.textContent = item.quantity;

        // Increase button
        const increaseButton = document.createElement("button");
        increaseButton.type = "button";
        increaseButton.textContent = "+";

        increaseButton.addEventListener("click", function() {

            item.quantity++;

            updateCart();

        });

        // Remove button
        const removeButton = document.createElement("button");
        removeButton.type = "button";
        removeButton.textContent = "Remove";
        removeButton.className = "remove-button";

        removeButton.addEventListener("click", function() {

            cart.splice(index, 1);

            updateCart();

        });

        // Add controls
        controls.appendChild(decreaseButton);
        controls.appendChild(quantityDisplay);
        controls.appendChild(increaseButton);
        controls.appendChild(removeButton);

        // Add everything to the cart item
        cartItem.appendChild(productName);
        cartItem.appendChild(productPrice);
        cartItem.appendChild(controls);

        cartItemsContainer.appendChild(cartItem);

    });


    // 5. Update cart count and total
    cartCount.textContent = totalItems;

    cartTotal.textContent = totalPrice;

}


// 6. Send cart data to Flask when customer submits the form
if (checkoutForm) {

    checkoutForm.addEventListener("submit", function() {

        // Convert the JavaScript cart into JSON
        const cartJSON = JSON.stringify(cart);

        // Store JSON in the hidden HTML input
        cartDataInput.value = cartJSON;

    });

}


// 7. Display the initial empty cart
updateCart();
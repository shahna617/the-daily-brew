# ☕ The Daily Brew

A full-stack coffee shop website built using **HTML, CSS, JavaScript, Python, Flask and SQLite**.

Customers can explore the café menu, add products to their cart and place orders. Administrators can securely log in to view and manage customer order information.

## ✨ Features

### Customer Website
- Responsive coffee shop landing page.
- About, Menu and Contact sections.
- Add products to shopping cart.
- Increase and decrease product quantities.
- Automatic cart total calculation.
- Customer checkout form.
- Order confirmation page.
- Form validation and error handling.

### Admin Dashboard
- Secure admin login.
- Password hashing using Werkzeug.
- Private configuration using environment variables.
- View customer orders.
- View customer contact information.
- View ordered products, quantities and prices.
- View total orders and total sales.
- Admin logout and protected order history.

## ☕ Menu

| Product | Price |
|---|---:|
| Cappuccino | ₹180 |
| Butter Croissant | ₹120 |
| Chocolate Cake | ₹200 |
| Iced Latte | ₹160 |

## 🛠️ Technologies Used

- HTML5
- CSS3
- JavaScript
- Python
- Flask
- SQLite
- Jinja2
- python-dotenv

## 📁 Project Structure

```text
the-daily-brew/
│
├── app.py
├── database.py
├── daily_brew.db
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── index.html
│   ├── order_success.html
│   ├── error.html
│   ├── orders.html
│   └── admin_login.html
│
└── static/
    ├── style.css
    ├── script.js
    └── images/
```

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/shahna617/the-daily-brew.git
```

### 2. Open the project folder

```bash
cd the-daily-brew
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root.

Add:

```env
SECRET_KEY=your_random_secret_key
ADMIN_USERNAME=admin
ADMIN_PASSWORD_HASH=your_generated_password_hash
```

Generate a password hash using:

```bash
python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('YourPrivatePassword'))"
```

Generate a random secret key using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Never upload your `.env` file or private credentials to GitHub.

### 7. Run the application

```bash
python app.py
```

Open the customer website:

`http://127.0.0.1:5000/`

Admin login:

`http://127.0.0.1:5000/admin/login`

Admin dashboard:

`http://127.0.0.1:5000/orders`

## 🔐 Security

- Admin passwords are stored as password hashes.
- Environment variables store sensitive configuration.
- The admin dashboard requires authentication.
- Logged-out users are redirected to the admin login page.

**Note:** This is a learning project. Additional security configuration is required before production deployment.

## 👩‍💻 Developer

**Shahna MC**

GitHub: [shahna617](https://github.com/shahna617)

---

Made with ☕ and ❤️
# ☕ The Daily Brew

A full-stack coffee shop website built using **HTML, CSS, JavaScript, Python, Flask and PostgreSQL**.

Customers can explore the cafe menu, add products to their cart and place orders. Administrators can securely log in to view customer orders and their details.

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
- View order totals.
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
- PostgreSQL
- Neon Database
- Psycopg
- Jinja2
- python-dotenv
- Vercel

## 📁 Project Structure

```text
the-daily-brew/
│
├── app.py
├── database.py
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

## 🚀 How to Run the Project Locally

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

Add the following variables:

```env
SECRET_KEY=your_random_secret_key
ADMIN_USERNAME=admin
ADMIN_PASSWORD_HASH=your_generated_password_hash
DATABASE_URL=your_neon_postgresql_connection_string
```

Get your PostgreSQL connection string from your Neon dashboard.

Generate a password hash:

```bash
python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('YourPrivatePassword'))"
```

Generate a random secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 7. Create PostgreSQL tables

```bash
python database.py
```

This creates the `orders` and `order_items` tables in your Neon PostgreSQL database.

### 8. Run the application

```bash
python app.py
```

Open the customer website:

http://127.0.0.1:5000/

Admin login:

http://127.0.0.1:5000/admin/login

Admin orders:

http://127.0.0.1:5000/orders

## 🗄️ Database

The application uses **Neon PostgreSQL** as its database.

Two database tables are used:

- `orders` – stores customer details and order totals.
- `order_items` – stores products, quantities and prices associated with each order.

The database connection is managed using Psycopg and the `DATABASE_URL` environment variable.

## 🌐 Deployment

The application is deployed using Vercel.

To configure the deployment, add these environment variables in the Vercel project settings:

- `DATABASE_URL`
- `SECRET_KEY`
- `ADMIN_USERNAME`
- `ADMIN_PASSWORD_HASH`

Connect the GitHub repository to Vercel and deploy the application.

Make sure all required environment variables are configured before deployment.

## 🔐 Security

- Admin passwords are stored as password hashes.
- Sensitive configuration is stored in environment variables.
- The `.env` file is excluded from Git using `.gitignore`.
- Admin order history is protected by login authentication.

Never upload your `.env` file or private credentials to GitHub.

## 👩‍💻 Developer

**Shahna MC**

GitHub: https://github.com/shahna617

---

Made with ☕ and ❤️

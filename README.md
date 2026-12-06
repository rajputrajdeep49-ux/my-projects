# my-projects
My AI/ML projects and experiments as learn and build.  A place where I share my AI/ML projects and what I learn along the way.  My projects, experiments, and practice in Artificial Intelligence and Machine  Learning.
# Inventory Management System

A web-based Inventory Management System built using Python, Flask, and MySQL. This project helps manage products, suppliers, customers, purchases, sales, warehouses, and stock records.

## Features

- **Dashboard:** Overview of inventory management.
- **Product Management:** Add, edit, view, deactivate, and restore products.
- **Supplier Management:** Manage supplier records.
- **Customer Management:** Manage customer records.
- **Warehouse Management:** Manage warehouse information.
- **Purchase Management:** View purchase records.
- **Sales Management:** View sales records.
- **Stock Management:** View inventory stock information.
- **Inactive Products:** View and restore deactivated products.

## Technologies Used

- Python
- Flask
- MySQL
- HTML
- CSS
- Jinja2
- MySQL Connector
- python-dotenv

## Project Structure

```text
inventory_managment/
│
├── app.py
├── import_all_data.py
├── import_products.py
├── import_stock.py
├── requirements.txt
├── .env
├── .gitignore
│
├── data/
│   └── CSV files
│
├── static/
│   └── style.css
│
└── templates/
    ├── index.html
    ├── products.html
    ├── add_product.html
    ├── edit_product.html
    ├── inactive_products.html
    ├── customers.html
    ├── suppliers.html
    ├── warehouses.html
    ├── purchases.html
    ├── sales.html
    └── stock.html
```

## Database

Database name: `inventorydb`

Main tables:

- Categories
- Suppliers
- Customers
- Warehouses
- Products
- Stock
- Purchases
- PurchaseDetails
- Sales
- SalesDetails

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rajputrajdeep49-ux/my-projects.git
```

Open the inventory project folder in your terminal.

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL

Create the database in MySQL:

```sql
CREATE DATABASE inventorydb;
```

Create a `.env` file in the project root and configure your database credentials:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=inventorydb
```

Make sure the required database tables are created before running the application.

### 5. Run the application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

## Security

- Database credentials are stored in `.env`.
- `.env` and virtual environment folders are excluded using `.gitignore`.
- Never upload your actual database password to GitHub.

## Author

**Rajdeep Rajput**

GitHub: [rajputrajdeep49-ux](https://github.com/rajputrajdeep49-ux)

---

This project is developed for learning and demonstrating Python, Flask, MySQL, and web application development.

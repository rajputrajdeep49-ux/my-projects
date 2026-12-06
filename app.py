
from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


# ==========================================
# DASHBOARD
# ==========================================

@app.route("/")
def dashboard():
    connection = get_db_connection()
    cursor = connection.cursor()

    counts = {}

    tables = {
        "Products": "Products",
        "Suppliers": "Suppliers",
        "Customers": "Customers",
        "Stock": "Stock",
        "Purchases": "Purchases",
        "Sales": "Sales"
    }

    for key, table in tables.items():
        if table == "Products":
            cursor.execute(
                "SELECT COUNT(*) FROM Products WHERE IsActive = TRUE"
            )
        else:
            cursor.execute(f"SELECT COUNT(*) FROM `{table}`")

        counts[key] = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    # IMPORTANT: Your dashboard file is index.html
    return render_template("index.html", counts=counts)


# ==========================================
# PRODUCTS
# ==========================================

@app.route("/products")
def products():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            p.ProductID,
            p.ProductName,
            p.SKU,
            c.CategoryName,
            s.SupplierName,
            p.UnitPrice,
            p.ReorderLevel,
            p.Unit
        FROM Products p
        LEFT JOIN Categories c
            ON p.CategoryID = c.CategoryID
        LEFT JOIN Suppliers s
            ON p.SupplierID = s.SupplierID
        WHERE p.IsActive = TRUE
        ORDER BY p.ProductID DESC
    """)

    products = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("products.html", products=products)


# ==========================================
# ADD PRODUCT
# ==========================================

@app.route("/add-product", methods=["GET", "POST"])
def add_product():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    if request.method == "POST":
        product_name = request.form["ProductName"]
        sku = request.form["SKU"]
        category_id = request.form["CategoryID"]
        supplier_id = request.form["SupplierID"]
        unit_price = request.form["UnitPrice"]
        reorder_level = request.form["ReorderLevel"]
        unit = request.form["Unit"]

        try:
            cursor.execute("""
                INSERT INTO Products
                (
                    ProductName,
                    SKU,
                    CategoryID,
                    SupplierID,
                    UnitPrice,
                    ReorderLevel,
                    Unit
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (
                product_name,
                sku,
                category_id,
                supplier_id,
                unit_price,
                reorder_level,
                unit
            ))

            connection.commit()

        except mysql.connector.Error as error:
            connection.rollback()
            return f"Product add nahi hua: {error}", 400

        finally:
            cursor.close()
            connection.close()

        return redirect(url_for("products"))

    cursor.execute("SELECT * FROM Categories")
    categories = cursor.fetchall()

    cursor.execute("SELECT * FROM Suppliers")
    suppliers = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "add_product.html",
        categories=categories,
        suppliers=suppliers
    )


# ==========================================
# EDIT PRODUCT
# ==========================================

@app.route("/edit-product/<int:product_id>", methods=["GET", "POST"])
def edit_product(product_id):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        if request.method == "POST":

            product_name = request.form["ProductName"]
            sku = request.form["SKU"]
            category_id = request.form["CategoryID"]
            supplier_id = request.form["SupplierID"]
            unit_price = request.form["UnitPrice"]
            reorder_level = request.form["ReorderLevel"]
            unit = request.form["Unit"]

            cursor.execute("""
                UPDATE Products
                SET
                    ProductName = %s,
                    SKU = %s,
                    CategoryID = %s,
                    SupplierID = %s,
                    UnitPrice = %s,
                    ReorderLevel = %s,
                    Unit = %s
                WHERE ProductID = %s
                AND IsActive = TRUE
            """, (
                product_name,
                sku,
                category_id,
                supplier_id,
                unit_price,
                reorder_level,
                unit,
                product_id
            ))

            connection.commit()

            return redirect(url_for("products"))

        cursor.execute("""
            SELECT *
            FROM Products
            WHERE ProductID = %s
            AND IsActive = TRUE
        """, (product_id,))

        product = cursor.fetchone()

        if not product:
            return "Product not found or inactive.", 404

        cursor.execute("SELECT * FROM Categories")
        categories = cursor.fetchall()

        cursor.execute("SELECT * FROM Suppliers")
        suppliers = cursor.fetchall()

        return render_template(
            "edit_product.html",
            product=product,
            categories=categories,
            suppliers=suppliers
        )

    except mysql.connector.Error as error:
        connection.rollback()
        return f"Database error: {error}", 400

    finally:
        cursor.close()
        connection.close()


# ==========================================
# DEACTIVATE PRODUCT
# ==========================================

@app.route("/deactivate-product/<int:product_id>", methods=["POST"])
def deactivate_product(product_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE Products
            SET IsActive = FALSE
            WHERE ProductID = %s
            AND IsActive = TRUE
        """, (product_id,))

        if cursor.rowcount == 0:
            connection.rollback()
            return "Product not found or already deactivated.", 404

        connection.commit()

        return redirect(url_for("products"))

    except mysql.connector.Error as error:
        connection.rollback()
        return f"Product deactivate nahi hua: {error}", 400

    finally:
        cursor.close()
        connection.close()


# ==========================================
# INACTIVE PRODUCTS
# ==========================================

@app.route("/inactive-products")
def inactive_products():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                ProductID,
                ProductName,
                SKU,
                UnitPrice
            FROM Products
            WHERE IsActive = FALSE
            ORDER BY ProductID DESC
        """)

        products = cursor.fetchall()

        return render_template(
            "inactive_products.html",
            products=products
        )

    finally:
        cursor.close()
        connection.close()


# ==========================================
# RESTORE PRODUCT
# ==========================================

@app.route("/restore-product/<int:product_id>", methods=["POST"])
def restore_product(product_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE Products
            SET IsActive = TRUE
            WHERE ProductID = %s
            AND IsActive = FALSE
        """, (product_id,))

        if cursor.rowcount == 0:
            connection.rollback()
            return "Product not found or already active.", 404

        connection.commit()

        return redirect(url_for("inactive_products"))

    except mysql.connector.Error as error:
        connection.rollback()
        return f"Product restore nahi hua: {error}", 400

    finally:
        cursor.close()
        connection.close()


# ==========================================
# SUPPLIERS
# ==========================================

@app.route("/suppliers")
def suppliers():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM Suppliers")
    suppliers = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("suppliers.html", suppliers=suppliers)


# ==========================================
# CUSTOMERS
# ==========================================

@app.route("/customers")
def customers():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM Customers")
    customers = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("customers.html", customers=customers)


# ==========================================
# WAREHOUSES
# ==========================================

@app.route("/warehouses")
def warehouses():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM Warehouses")
    warehouses = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("warehouses.html", warehouses=warehouses)


# ==========================================
# PURCHASES
# ==========================================

@app.route("/purchases")
def purchases():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM Purchases")
    purchases = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("purchases.html", purchases=purchases)


# ==========================================
# SALES
# ==========================================

@app.route("/sales")
def sales():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM Sales")
    sales = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("sales.html", sales=sales)


# ==========================================
# STOCK
# ==========================================

@app.route("/stock")
def stock():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM Stock")
    stock = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("stock.html", stock=stock)


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":
    app.run(debug=True)

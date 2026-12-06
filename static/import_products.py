import csv
import mysql.connector

try:
    # CSV file read
    with open("data/Products_150.csv", newline="", encoding="utf-8-sig") as csv_file:
        rows = list(csv.DictReader(csv_file))

    print("CSV loaded successfully!")
    print("Total products:", len(rows))

    # MySQL connection
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Raj*1108",
        database="inventorydb"
    )

    cursor = conn.cursor()

    # Insert query
    query = """
    INSERT INTO Products
    (ProductName, SKU, CategoryID, SupplierID,
     UnitPrice, ReorderLevel, Unit)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    columns = (
        "ProductName",
        "SKU",
        "CategoryID",
        "SupplierID",
        "UnitPrice",
        "ReorderLevel",
        "Unit"
    )

    data = [
        tuple(row[column] for column in columns)
        for row in rows
    ]

    cursor.executemany(query, data)

    conn.commit()

    print("Products imported successfully!")
    print("Rows inserted:", cursor.rowcount)

except Exception as e:
    print("Error:", e)

finally:
    try:
        cursor.close()
        conn.close()
        print("Database connection closed.")
    except:
        pass
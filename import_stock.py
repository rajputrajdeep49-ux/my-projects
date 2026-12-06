import csv
import mysql.connector

try:
    # 1. Read CSV
    with open("data/Stock.csv", newline="", encoding="utf-8-sig") as csv_file:
        rows = list(csv.DictReader(csv_file))

    print("CSV loaded successfully!")
    print("Total stock records:", len(rows))

    # 2. Connect to MySQL
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Raj*1108",
        database="inventorydb"
    )

    cursor = conn.cursor()

    # 3. Insert query
    query = """
    INSERT INTO Stock
    (ProductID, WarehouseID, Quantity)
    VALUES (%s, %s, %s)
    """

    # 4. Convert CSV data
    data = [
        (
            int(row["ProductID"]),
            int(row["WarehouseID"]),
            int(row["Quantity"])
        )
        for row in rows
    ]

    # 5. Insert all stock records
    cursor.executemany(query, data)

    # 6. Save changes
    conn.commit()

    print("Stock imported successfully!")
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
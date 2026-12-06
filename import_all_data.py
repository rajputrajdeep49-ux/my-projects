import csv
import mysql.connector


# -----------------------------
# MySQL Connection
# -----------------------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Raj*1108",
    database="inventorydb"
)

cursor = conn.cursor()


# -----------------------------
# Function to read CSV
# -----------------------------
def read_csv(filename):
    with open(filename, newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


# ==================================================
# 1. IMPORT PURCHASES
# ==================================================

#rows = read_csv("data/Purchases.csv")

#print("\nPurchases CSV records:", len(rows))

#query = """
#INSERT INTO Purchases
#(SupplierID, WarehouseID, PurchaseDate, InvoiceNo, TotalAmount, Status)
#VALUES (%s, %s, %s, %s, %s, %s)
#"""

#data = [
 #   (
  #      int(row["SupplierID"]),
   #     int(row["WarehouseID"]),
      #  row["PurchaseDate"],
     #   row["InvoiceNo"],
    #    float(row["TotalAmount"]),
   #     row["Status"]
  #  )
 #   for row in rows
#]

#cursor.executemany(query, data)
#conn.commit()

#print("Purchases imported:", cursor.rowcount)


# ==================================================
# 2. IMPORT PURCHASE DETAILS
# ==================================================

#rows = read_csv("data/PurchaseDetails.csv")

#print("\nPurchaseDetails CSV records:", len(rows))

#query = """
#INSERT INTO PurchaseDetails
#(PurchaseID, ProductID, Quantity, UnitCost)
#VALUES (%s, %s, %s, %s)
#"""

#data = [
 #   (
  #      int(row["PurchaseID"]),
   #     int(row["ProductID"]),
    #    int(row["Quantity"]),
     #   float(row["UnitCost"])
   # )
    #for row in rows
#]

#cursor.executemany(query, data)
#conn.commit()

#print("PurchaseDetails imported:", cursor.rowcount)


# ==================================================
# 3. IMPORT SALES
# ==================================================

#rows = read_csv("data/Sales.csv")

#print("\nSales CSV records:", len(rows))

#query = """
#INSERT INTO Sales
#(CustomerID, WarehouseID, SaleDate, InvoiceNo, TotalAmount, Status)
#VALUES (%s, %s, %s, %s, %s, %s)
#"""

#data = [
 #   (
  #      int(row["CustomerID"]),
   #     int(row["WarehouseID"]),
      #  row["SaleDate"],
     #   row["InvoiceNo"],
    #    float(row["TotalAmount"]),
   #     row["Status"]
  #  )
   # for row in rows
#]

#cursor.executemany(query, data)
#conn.commit()

#print("Sales imported:", cursor.rowcount)


# ==================================================
# 4. IMPORT SALES DETAILS
# ==================================================

rows = read_csv("data/SalesDetails.csv")

print("\nSalesDetails CSV records:", len(rows))

query = """
INSERT INTO SalesDetails
(SaleID, ProductID, Quantity, UnitPrice)
VALUES (%s, %s, %s, %s)
"""

data = [
    (
        int(row["SaleID"]),
        int(row["ProductID"]),
        int(row["Quantity"]),
        float(row["UnitPrice"])
    )
    for row in rows
]

cursor.executemany(query, data)
conn.commit()

print("SalesDetails imported:", cursor.rowcount)


# -----------------------------
# Finish
# -----------------------------

cursor.close()
conn.close()

print("\n================================")
print("ALL DATA IMPORTED SUCCESSFULLY")
print("================================")
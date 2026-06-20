import mysql.connector
from tabulate import tabulate

# ---------------- DATABASE CONNECTION ---------------- #

conn = mysql.connector.connect(
    host="localhost",
    user="root",          # Change if needed
    password="Prachi@2004",   # Enter your MySQL password
    database="inventory_db"
)

cursor = conn.cursor()

# ---------------- FUNCTIONS ---------------- #

def add_product():
    product_id = input("Enter Product ID: ")

    cursor.execute(
        "SELECT * FROM products WHERE product_id=%s",
        (product_id,)
    )

    if cursor.fetchone():
        print("❌ Product ID already exists!")
        return

    name = input("Enter Product Name: ")

    try:
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price: "))
    except:
        print("❌ Invalid quantity or price.")
        return

    category = input("Enter Category: ")

    if quantity < 0 or price < 0:
        print("❌ Quantity and Price cannot be negative.")
        return

    query = """
    INSERT INTO products
    VALUES (%s,%s,%s,%s,%s)
    """

    values = (product_id, name, quantity, price, category)

    cursor.execute(query, values)
    conn.commit()

    print("✅ Product Added Successfully")


def view_products():
    cursor.execute("SELECT * FROM products")
    data = cursor.fetchall()

    if len(data) == 0:
        print("No Products Available.")
        return

    headers = [
        "Product ID",
        "Name",
        "Quantity",
        "Price",
        "Category"
    ]

    print(tabulate(data, headers=headers, tablefmt="grid"))


def update_product():
    pid = input("Enter Product ID to Update: ")

    cursor.execute(
        "SELECT * FROM products WHERE product_id=%s",
        (pid,)
    )

    if not cursor.fetchone():
        print("❌ Product Not Found")
        return

    print("\n1. Update Quantity")
    print("2. Update Price")

    choice = input("Choose Option: ")

    if choice == '1':
        qty = int(input("Enter New Quantity: "))

        if qty < 0:
            print("Invalid Quantity")
            return

        cursor.execute(
            "UPDATE products SET quantity=%s WHERE product_id=%s",
            (qty, pid)
        )

    elif choice == '2':
        price = float(input("Enter New Price: "))

        if price < 0:
            print("Invalid Price")
            return

        cursor.execute(
            "UPDATE products SET price=%s WHERE product_id=%s",
            (price, pid)
        )

    else:
        print("Invalid Choice")
        return

    conn.commit()
    print("✅ Product Updated Successfully")


def delete_product():
    pid = input("Enter Product ID to Delete: ")

    cursor.execute(
        "SELECT * FROM products WHERE product_id=%s",
        (pid,)
    )

    if not cursor.fetchone():
        print("❌ Product Not Found")
        return

    cursor.execute(
        "DELETE FROM products WHERE product_id=%s",
        (pid,)
    )

    conn.commit()
    print("✅ Product Deleted Successfully")


def low_stock_report():
    limit = int(input("Enter Low Stock Threshold: "))

    cursor.execute(
        "SELECT * FROM products WHERE quantity < %s",
        (limit,)
    )

    data = cursor.fetchall()

    if len(data) == 0:
        print("No Low Stock Products")
        return

    print("\n===== LOW STOCK REPORT =====\n")

    headers = [
        "Product ID",
        "Name",
        "Quantity",
        "Price",
        "Category"
    ]

    print(tabulate(data, headers=headers, tablefmt="grid"))


def product_count():
    cursor.execute("SELECT COUNT(*) FROM products")
    count = cursor.fetchone()[0]

    print("\nTotal Products:", count)


# ------------ BULK UPDATE FEATURE ------------ #

def bulk_update():
    print("\nEnter product updates.")
    print("Type 'done' when finished.\n")

    while True:
        pid = input("Product ID: ")

        if pid.lower() == "done":
            break

        qty = int(input("New Quantity: "))

        cursor.execute(
            "UPDATE products SET quantity=%s WHERE product_id=%s",
            (qty, pid)
        )

    conn.commit()
    print("✅ Bulk Update Completed")


# ---------------- MAIN MENU ---------------- #

while True:

    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
    print("1. Add Product")
    print("2. View Products")
    print("3. Update Product")
    print("4. Delete Product")
    print("5. Low Stock Report")
    print("6. Product Count")
    print("7. Bulk Update")
    print("8. Exit")

    choice = input("Enter Choice: ")

    if choice == '1':
        add_product()

    elif choice == '2':
        view_products()

    elif choice == '3':
        update_product()

    elif choice == '4':
        delete_product()

    elif choice == '5':
        low_stock_report()

    elif choice == '6':
        product_count()

    elif choice == '7':
        bulk_update()

    elif choice == '8':
        print("Exiting...")
        break

    else:
        print("Invalid Choice")

cursor.close()
conn.close()
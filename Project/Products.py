import sqlite3

# ------------------ Database Setup ------------------
conn = sqlite3.connect('inventory.db')
cursor = conn.cursor()

cursor.execute('DROP TABLE IF EXISTS products')
cursor.execute('''
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT,
    quantity INTEGER,
    price REAL
)
''')
conn.commit()

# ------------------ CRUD Functions ------------------

def add_product(name, category, quantity, price):
    cursor.execute(
        'INSERT INTO products (name, category, quantity, price) VALUES (?, ?, ?, ?)',
        (name, category, quantity, price)
    )
    conn.commit()
    print(f"Product '{name}' added successfully!")


def view_products():
    cursor.execute('SELECT * FROM products')
    rows = cursor.fetchall()
    print("\n Inventory List:")
    if not rows:
        print("No products found.")
    for row in rows:
        print(row)


def search_product(name):
    cursor.execute('SELECT * FROM products WHERE name LIKE ?', ('%' + name + '%',))
    results = cursor.fetchall()
    if results:
        print("\n Search Results:")
        for r in results:
            print(r)
    else:
        print(" No product found with that name.")


def update_product(product_id, quantity, price):
    cursor.execute(
        'UPDATE products SET quantity=?, price=? WHERE id=?',
        (quantity, price, product_id)
    )
    conn.commit()
    print(" Product updated successfully.")


def delete_product(product_id):
    cursor.execute('DELETE FROM products WHERE id=?', (product_id,))
    conn.commit()
    print(" Product deleted successfully.")


def total_value():
    cursor.execute('SELECT SUM(quantity * price) FROM products')
    total = cursor.fetchone()[0]
    print(f"\n Total Inventory Value: ₹{total if total else 0:.2f}")


# ------------------ Menu System ------------------
while True:
    print("\n===== Inventory Management System =====")
    print("1. Add Product")
    print("2. View All Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Show Total Inventory Value")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == '1':
        name = input("Enter product name: ")
        category = input("Enter category: ")
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))
        add_product(name, category, quantity, price)

    elif choice == '2':
        view_products()

    elif choice == '3':
        name = input("Enter product name to search: ")
        search_product(name)

    elif choice == '4':
        pid = int(input("Enter product ID to update: "))
        quantity = int(input("Enter new quantity: "))
        price = float(input("Enter new price: "))
        update_product(pid, quantity, price)

    elif choice == '5':
        pid = int(input("Enter product ID to delete: "))
        delete_product(pid)

    elif choice == '6':
        total_value()

    elif choice == '7':
        print("Exiting program.")
        break

    else:
        print("Invalid choice! Try again.")

# ------------------ Close Connection ------------------
conn.close()

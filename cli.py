import requests

BASE_URL = "http://127.0.0.1:5000"


# -----------------------------
# VIEW ALL ITEMS
# -----------------------------
def view_all_items():
    response = requests.get(f"{BASE_URL}/inventory")

    if response.status_code == 200:
        items = response.json()

        if not items:
            print("\nNo inventory items found.\n")
            return

        print("\n===== INVENTORY =====")
        for item in items:
            print(f"""
ID: {item['id']}
Name: {item['name']}
Barcode: {item['barcode']}
Price: KES {item['price']}
Stock: {item['stock']}
--------------------------""")
    else:
        print("Failed to fetch inventory.")


# -----------------------------
# VIEW ONE ITEM
# -----------------------------
def view_item():
    item_id = input("Enter Item ID: ")

    response = requests.get(f"{BASE_URL}/inventory/{item_id}")

    if response.status_code == 200:
        item = response.json()

        print(f"""
ID: {item['id']}
Name: {item['name']}
Barcode: {item['barcode']}
Price: KES {item['price']}
Stock: {item['stock']}
""")
    else:
        print(response.json().get("error"))


# -----------------------------
# ADD ITEM
# -----------------------------
def add_item():

    data = {
        "name": input("Product Name: "),
        "barcode": input("Barcode: "),
        "price": float(input("Price: ")),
        "stock": int(input("Stock: "))
    }

    response = requests.post(
        f"{BASE_URL}/inventory",
        json=data
    )

    print(response.json())


# -----------------------------
# UPDATE ITEM
# -----------------------------
def update_item():

    item_id = input("Item ID: ")

    data = {
        "price": float(input("New Price: ")),
        "stock": int(input("New Stock: "))
    }

    response = requests.patch(
        f"{BASE_URL}/inventory/{item_id}",
        json=data
    )

    print(response.json())


# -----------------------------
# DELETE ITEM
# -----------------------------
def delete_item():

    item_id = input("Item ID: ")

    response = requests.delete(
        f"{BASE_URL}/inventory/{item_id}"
    )

    print(response.json())


# -----------------------------
# SEARCH OPENFOODFACTS
# -----------------------------
def search_product():

    barcode = input("Enter Barcode: ")

    response = requests.get(
        f"{BASE_URL}/product/{barcode}"
    )

    data = response.json()

    if response.status_code == 200:

        product = data["product"]

        print("\n===== PRODUCT FOUND =====")

        print(f"Name: {product['product_name']}")
        print(f"Brand: {product['brands']}")
        print(f"Ingredients: {product['ingredients']}")
        print(f"Categories: {product['categories']}")
        print(f"Image: {product['image']}")

    else:
        print(data["message"])


# -----------------------------
# MENU
# -----------------------------
def menu():

    while True:

        print("""
===============================
 Inventory Management System
===============================

1. View All Inventory
2. View One Item
3. Add Item
4. Update Item
5. Delete Item
6. Search Product
7. Exit
""")

        choice = input("Choose an option: ")

        if choice == "1":
            view_all_items()

        elif choice == "2":
            view_item()

        elif choice == "3":
            add_item()

        elif choice == "4":
            update_item()

        elif choice == "5":
            delete_item()

        elif choice == "6":
            search_product()

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


# -----------------------------
# START PROGRAM
# -----------------------------
if __name__ == "__main__":
    menu()
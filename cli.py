import requests

BASE_URL = "http://127.0.0.1:5000"

while True:

    print("\nInventory System")
    print("1. View Inventory")
    print("2. Add Product")
    print("3. Update Product")
    print("4. Delete Product")
    print("5. Exit")

    choice = input("Select option: ")

    if choice == "1":

        response = requests.get(
            f"{BASE_URL}/inventory"
        )

        print(response.json())

    elif choice == "2":

        name = input("Product name: ")
        brand = input("Brand: ")
        price = float(input("Price: "))
        stock = int(input("Stock: "))

        data = {
            "product_name": name,
            "brand": brand,
            "price": price,
            "stock": stock
        }

        response = requests.post(
            f"{BASE_URL}/inventory",
            json=data
        )

        print(response.json())

    elif choice == "3":

        item_id = input("ID: ")

        price = float(input("New price: "))
        stock = int(input("New stock: "))

        response = requests.patch(
            f"{BASE_URL}/inventory/{item_id}",
            json={
                "price": price,
                "stock": stock
            }
        )

        print(response.json())

    elif choice == "4":

        item_id = input("ID: ")

        response = requests.delete(
            f"{BASE_URL}/inventory/{item_id}"
        )

        print(response.json())

    elif choice == "5":
        break
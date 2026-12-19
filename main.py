
from product import Product
from inventory import Inventory
from search import binary_search, update_quantity, update_price

inventory = Inventory()


def display_menu():
    print("\n===== Inventory Management System =====")
    print("1. Add Product")
    print("2. Search Product")
    print("3. Update Quantity")
    print("4. Remove Product")
    print("5. Display Inventory")
    print("6. Show Low Stock")
    print("7. Update Price")
    print("8. Exit")


while True:
    display_menu()

    choice = input("Enter your choice (1-8): ")

    # Add Product
    if choice == "1":
        name = input("Enter product name: ")
        product_id = int(input("Enter product ID: "))
        price = float(input("Enter product price: "))
        quantity = int(input("Enter product quantity: "))

        product = Product(name, price, product_id, quantity)
        inventory.add_product(product)

        print("Product added successfully!")

    # Search Product
    elif choice == "2":
        target_id = int(input("Enter product ID to search: "))

        result = binary_search(inventory.products, target_id)

        if result is not None:
            print("Product found!")
            print("Name:", result.name)
            print("ID:", result.id)
            print("Price:", result.price)
            print("Quantity:", result.quantity)
        else:
            print("Product does not exist")

    # Update Quantity
    elif choice == "3":
        target_id = int(input("Enter product ID: "))
        new_quantity = int(input("Enter new quantity: "))

        result = update_quantity(
            inventory.products, target_id, new_quantity
        )

        print(result)

    # Remove Product
    elif choice == "4":
        target_id = int(input("Enter product ID to remove: "))

        result = inventory.remove_product(target_id)
        print(result)

    # Display Inventory
    elif choice == "5":
        inventory_data = inventory.display_inventory()

        if len(inventory_data) == 0:
            print("Inventory is empty")
        else:
            for product in inventory_data:
                print("--------------------")
                print("Name:", product["Name"])
                print("ID:", product["ID"])
                print("Price:", product["Price"])
                print("Quantity:", product["Quantity"])

    # Show Low Stock
    elif choice == "6":
        threshold = int(input("Enter the minimum stock threshold: "))
        inventory.show_low_stock(threshold)

    # Update Price
    elif choice == "7":
        target_id = int(input("Enter product ID: "))
        new_price = float(input("Enter new price: "))

        result = update_price(
            inventory.products, target_id, new_price
        )

        print(result)

    # Exit
    elif choice == "8":
        print("Thank you for using Inventory Management System!")
        break

    else:
        print("Invalid choice! Please enter a number from 1 to 8.")

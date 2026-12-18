from product import Product 
from inventory import Inventory 

def binary_search(products, target_id):
    products.sort(key=lambda product: product.ID)
    low = 0
    high = len(products) - 1

    while low <= high:
        mid = (low + high) // 2

        if products[mid].id == target_id:
            return products[mid]

        elif products[mid].id < target_id:
            low = mid + 1

        else:
            high = mid - 1

    return None

def update_quantity(products,target_id,new_quantity):
    target_product = binary_search(products,target_id)

    if target_product is not None :
        target_product.quantity = new_quantity 
        return "Quantity updated successfully"
    else:
        return "Product does not exist"

def update_price(products,target_id,new_price):
    target_product = binary_search(products,target_id)

    if target_product is not None :
        target_product.price = new_price
        return "Price updated successfully"
    else:
        return "Product does not exist"






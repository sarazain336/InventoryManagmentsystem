from product import Product 
from validation import validate_quantity, validate_price

def binary_search(products, target_id):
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
    validate_quantity(new_quantity)
    target_product = binary_search(products,target_id)

    if target_product is not None :
        target_product.quantity = new_quantity 
        return "Quantity updated successfully"
    else:
        return "Product does not exist"


def update_price(products,target_id,new_price):
    validate_price(new_price)
    target_product = binary_search(products,target_id)

    if target_product is not None :
        target_product.price = new_price
        return "Price updated successfully"
    else:
        return "Product does not exist"







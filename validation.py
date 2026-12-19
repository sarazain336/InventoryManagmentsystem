
def validate_price(price):
    if not isinstance(price, (int, float)):
        raise ValueError("Price must be a number")

    if price < 0:
        raise ValueError("Price cannot be negative")

    return True


def validate_quantity(quantity):
    if not isinstance(quantity, int) or isinstance(quantity, bool):
        raise ValueError("Quantity must be an integer")

    if quantity < 0:
        raise ValueError("Quantity cannot be negative")

    return True


def validate_id(product_id):
    if not isinstance(product_id, int) or isinstance(product_id, bool):
        raise ValueError("Product ID must be an integer")

    if product_id <= 0:
        raise ValueError("Product ID must be positive")

    return True


def validate_name(name):
    if not isinstance(name, str):
        raise ValueError("Product name must be text")

    if not name.strip():
        raise ValueError("Product name cannot be empty")

    return True

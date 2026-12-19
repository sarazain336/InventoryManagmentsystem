from validation import validate_name, validate_id, validate_price, validate_quantity


class Product:
    def __init__(self, name, price, id, quantity):

        validate_name(name)
        validate_id(id)
        validate_price(price)
        validate_quantity(quantity)

        self.name = name
        self.price = price
        self.id = id
        self.quantity = quantity



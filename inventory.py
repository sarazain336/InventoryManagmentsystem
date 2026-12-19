from product import Product
from search import binary_search 

class Inventory:
    def __init__(self):
        self.products = [] #stores the project objects not only the name or the id of the product 

    def add_product(self, product):
        for existing_product in self.products :
            if existing_product.id == product.id :
                raise ValueError ("This id is already exists")
        self.products.append(product)
        self.products.sort(key=lambda product:product.id)

    def remove_product(self,id):
        for product in self.products:
            if product.id == id:
                self.products.remove(product)
                return "product has been removed"
        return "product does not exist"

    

    def display_inventory (self) :
        inventory_data = []

        for product in self.products :
            product_data = {}

            product_data["Name"] = product.name
            product_data["ID"] = product.id
            product_data["Price"] = product.price
            product_data["Quantity"] = product.quantity

            inventory_data.append(product_data)

        return  inventory_data

            

        
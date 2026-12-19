from product import Product

class Node :
    def __init__(self,product):
        self.product = product 
        self.next = None  
class Linkedlist :
    def __init__(self):
        self.head = None 

    def insert_last(self, product):
        new_node = Node(product)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        while current is not None:
            print(current.product.name)
            current = current.next

    def insert_first(self, product):
        new_node = Node(product)
        new_node.next = self.head
        self.head = new_node

    def search(self, target_id):
        current = self.head

        while current is not None:
            if current.product.id == target_id:
                return current.product

            current = current.next

        return None

    def delete(self, target_id):
        current = self.head
        previous = None

        while current is not None:
            if current.product.id == target_id:

                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                return True

            previous = current
            current = current.next

        return False

    def is_empty(self):
        return self.head is None

def get_low_stock(products, threshold):
    l1 = Linkedlist()
    for product in products :
        if product.quantity < threshold:
            l1.insert_last(product)
    return l1

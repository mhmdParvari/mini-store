# from models.product import Product

class CartItem:
    def __init__(self, product: Product, quantity: int):
        self.product = product
        self.quantity = quantity

    def show(self):
        print(f'{self.product.name}  x{self.quantity} --> ${self.quantity*self.product.price}')

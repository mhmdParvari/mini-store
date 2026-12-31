from models.cartItem import CartItem

class Cart:
    def __init__(self):
        self.items = []

    def view_items(self):
        sum = 0
        for i, item in enumerate(self.items, start=1):
            print(f'[{i}]', end=' ')
            item.show()
            sum += item.product.price * item.quantity
        if len(self.items):
            print(f'Total: &{sum}')
        else:
            print('Empty Cart')
        print()

    def contains(self, product):
        for item in self.items:
            if item.product.name == product.name and item.product.price == product.price:
                return item
        return None

    def add_to_cart(self, product, quantity):
        self.items.append(CartItem(product, quantity))

import json
from models.product import Product

class Store:
    def __init__(self, data_manager):
        self.products = []
        self.data_manager = data_manager

    def add_product(self, name, price, stock):
        for p in self.products:
            if p.name.lower() == name.lower() and p.price == price:
                p.stock += stock
                return
        self.products.append(Product(name, price, stock))

    def view_products(self):
        for i, product in enumerate(self.products, start=1):
            # if product.stock > 0:
            print(f'[{i}]', end=' ')
            product.show()
        print()
    
    def find_product(self, name, price):
        for p in self.products:
            if p.name == name and p.price == price:
                return p 
        return None

    def save(self):
        self.data_manager.save_data([product.__dict__ for product in self.products])

    def load(self):
        dict_products = self.data_manager.load_data()
        if not dict_products: 
            return
        for product in dict_products:
            self.add_product(product['name'], product['price'], product['stock'])
    # def save_products(self):
    #     data = json.dumps([product.__dict__ for product in self.products])
    #     with open('products.json', 'w') as file:
    #         file.write(data)

    # def load_products(self):
    #     try:
    #         with open('products.json', 'r') as file:
    #             products = json.loads(file.read())
    #     except:
    #         return
    #     for p in products:
    #         self.add_product(p['name'], p['price'], p['stock'])



    
import cli
from store import Store
from models.cart import Cart
from file_manager import JsonManager

def main():
    while True:
        data = JsonManager()
        store = Store(data)
        store.load()
        role = cli.role_select()
        
        if role == '2':
            if cli.manager_verification():
                while True:
                    choice = cli.manager_menu()
                    if choice == '1':
                        store.view_products()
                    if choice == '2':
                        product = cli.manager_add_product()
                        if not product[2]:
                            continue
                        store.add_product(product[0], product[1], product[2])
                        store.save()
                        print('Product added successfully')
                    if choice == '3':
                        break
        if role == '1':
            if not store.products:
                print('Store is empty!')
                continue
            cart = Cart()
            store.view_products()
            while True:
                choice = cli.customer_menu()
                if choice == '1':
                    cart_product, quanatity = cli.add_to_cart_menu(store)
                    if not quanatity:
                        continue
                    already_in_cart = cart.contains(cart_product)
                    if already_in_cart:
                        already_in_cart.quantity += quanatity
                    else:
                        cart.add_to_cart(cart_product, quanatity)
                    cart_product.stock -= quanatity
                    if not cart_product.stock:
                        store.products.remove(cart_product)
                    store.save()
                if choice == '2':
                    cart.view_items()
                if choice == '3':
                    ind = cli.remove_from_cart(cart)
                    if ind == -1:
                        continue
                    removed_item = cart.items[ind]
                    p = store.find_product(removed_item.product.name, removed_item.product.price)
                    if p:
                        p.stock += removed_item.quantity
                    else:
                        store.add_product(removed_item.product.name, removed_item.product.price, removed_item.quantity)
                    cart.items.pop(ind)
                    store.save()
                    print('Removed successfully')
                if choice == '4':
                    cart.view_items()
                    if cli.checkout(not bool(cart.items)):
                        break
                if choice == '5':
                    break
        if role == '3':
            break



if __name__ == '__main__':
    main()
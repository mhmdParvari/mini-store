import os
import subprocess

def clear_cli():
    subprocess.run('cls' if os.name == 'nt' else 'clear', shell=True)

def role_select():
    while True:
        print('1. Customer')
        print('2. Manager')
        print('3. Quit')
        choice = input('Select your role: ')
        clear_cli()
        if not (choice == '1' or choice == '2' or choice == '3'):
            clear_cli()
            print('Please choose from the menu!\n')
            continue
        return choice

def manager_verification():
    while True:
        print('Enter username and password (0 in both to quit)')
        input_user = input('username: ')
        input_pass = input('password: ')
        clear_cli()
        if input_user == 'admin' and input_pass == '1234':
            return True
        if input_user == '0' and input_pass == '0':
            return False
        print('Wrong username or password!')

def manager_menu():
    while True:
        print('1. View products')
        print('2. Add product')
        print('3. Quit')
        choice = input('Enter your choice: ')
        clear_cli()
        if choice == '1' or choice == '2' or choice == '3':
            return choice
        print('Please choose from the menu!\n')

def manager_add_product():
    clear_cli()
    while True:
        name = input('Enter product name: ')
        try:
            price = float(input('Enter product price: '))
            stock = int(input('Enter product stock (0 to cancel): '))
            if price < 0 or stock < 0:
                raise ValueError
            break
        except:
            clear_cli()
            print('Enter a valid number!')
    clear_cli()
    return name, price, stock

def customer_menu():
    while True:
        print('1. Add item to cart')
        print('2. View cart')
        print('3. Remove item from cart')
        print('4. Checkout')
        print('5. Quit')
        choice = input('Enter your choice: ')
        clear_cli()
        if choice == '1' or choice == '2' or choice == '3' or choice == '4' or choice == '5':
            return choice
        print('Please choose from the menu!\n')

def add_to_cart_menu(store):
    while True:
        store.view_products()
        try:
            ind = int(input('Enter the number of the product: ')) - 1
            if not (0 <= ind < len(store.products)):
                raise ValueError('Invalid input!')
            product = store.products[ind]
            quantity = int(input('How many do you want (0 to cancel): '))
            if quantity < 0:
                raise ValueError('Invalid input!')
            if product.stock < quantity:
                raise ValueError('More than the current stock!')
            break
        except ValueError as e:
            clear_cli()
            print(str(e))
    clear_cli()
    if quantity: 
        print('Added to cart successfully')
    return product, quantity

def remove_from_cart(cart):
    while True:
        cart.view_items()
        try:
            ind = int(input('Enter the number of the product (0 to cancel): ')) - 1
            if not (-1 <= ind < len(cart.items)): # -1 means cancel
                raise 
            break
        except:
            clear_cli()
            print('Invalid input!')
    clear_cli()
    return ind

def checkout(is_empty):
    if is_empty:
        print('Your cart is empty!')
        return False
    print('--------------------------')
    print('Your purchase has been finalized!')
    print('Your order will be delivered in a million years :)')
    print('Thank you for choosing our shop <3')
    input()
    clear_cli()
    return True


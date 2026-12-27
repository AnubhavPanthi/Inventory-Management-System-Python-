"""
Main.py
--------

Entry point for the MedStore System. Provides a menu-driven interface for users
to interact with the inventory management system. Supports displaying inventory,
selling medicines to customers, restocking from suppliers, and quitting the program.

Key Features:
- Handles user input and directs flow to appropriate modules.
- Implements exception handling for invalid numeric inputs.
- Ensures validation of units (tablet/strip).
- Generates invoices for both sales and restocks.

This file acts as the controller, coordinating between user actions and backend logic.
"""

#import functions as per requirement.
from ReadWrite import data_read
from Display import stock_display
from Operations import sell, restock

inventory_file = './Medicine Inventory.txt'

def main():
    while True:
        print('\nWelcome to the MedStore System')
        print('1. Display current inventory')
        print('2. Sell medicine to customers')
        print('3. Restock medicine from suppliers')
        print('4. Quit')
        choice = input('Enter a choice in numbers, from 1-4: ')
#using the choice as a navigator
        if choice == '1':
            stock_display(data_read(inventory_file))
        elif choice == '2':
            try:
                customer_name = input("Enter the name of the customer: ")
                medicine = input("Enter the medicine you want to purchase: ")
                unit = input("Enter the unit (tablet/strip): ")
                quantity = int(input("Enter the quantity to purchase: "))
                print("Processing.......")
                filename = sell(customer_name, medicine, unit, quantity)
                print("Your invoice has been generated.", filename)
            except ValueError:
                print("Quantity must be in number.")
        elif choice == '3':
            supplier_name = input("Enter the name of the supplier: ")
            medicine = input("Enter the name of the medicine you want to restock: ")
            unit = input("Enter the unit (tablet/strip): ")
            try:
                quantity = int(input("Enter the quantity to restock "))
            except ValueError:
                print("Quantity must be in number.")
            try:
                rate = int(input("Enter the rate per unit: "))
            except ValueError:
                print("Rate must be in number.")
            print("Processing.......")
            filename = restock(supplier_name, medicine, unit, quantity, rate)
            print("Your invoice has been generated.", filename)
        elif choice == '4':
            print("Ending system....")
            break

        
main()

"""
Operations.py
--------------

Contains core business logic for the MedStore System. Handles calculations and
updates related to selling and restocking medicines.

Key Features:
- Validates units and quantities during transactions.
- Calculates discounts, final costs, and updates inventory quantities.
- Provides reusable functions for both sales and restock operations.

This module encapsulates the computational logic, keeping the system modular and maintainable.
"""
from ReadWrite import data_read, data_write
from Invoice import purchase_invoice, restock_invoice

inventory_file = './Medicine Inventory.txt'

def sell(customer_name, medicine, unit, quantity):
    try:
        stock_list = data_read(inventory_file)
    except FileNotFoundError:
        return "Inventory file not found."
    for item in stock_list:
        if item[0].strip().lower() == medicine.strip().lower():
            try:
                if unit == 'tablet':
                    price = int(item[3]) * quantity
                    discount = 0
                    item[2] = str(int(item[2]) - quantity)
                elif unit == 'strip':
                    price = int(item[4]) * quantity
                    if quantity >= 2:
                        discount = price * 0.05
                    else:
                        discount = 0
                    item[2] = str(int(item[2]) - (quantity * int(item[5])))
                else:
                    return "Invalid Unit. Please try again."
            except ValueError:
                return "Invalid numeric value in inventory file"

            final = price - discount
            try:  
                data_write(inventory_file, stock_list)
            except Exception:
                return "Can't write in inventory file."

            items = [{"medicine": item[0], "brand": item[1], "unit": unit, "quantity": quantity, "price": price, "discount": discount,"final_cost": final}]
            
            return purchase_invoice(customer_name, items)
    return "Medicine not found"
    

def restock(supplier_name, medicine, unit, quantity, rate):
    try:
        stock_list = data_read(inventory_file)
    except FileNotFoundError:
        return "Inventory file not Found."
    for item in stock_list:
        if item[0].strip().lower() == medicine.strip().lower():
            try:
                if unit == 'tablet':
                    item[2] = str(int(item[2]) + quantity)
                    final = rate * quantity
                elif unit == 'strip':
                    item[2] = str(int(item[2]) + (quantity * int(item[5])))
                    final = rate * quantity
                else:
                    return "Invalid Unit. Please try again."
            except ValueError:
                return "Invalid numeric value in inventory file."
            try:
                data_write(inventory_file, stock_list)
            except Exception:
                return "Can't write in inventory file."

            items = [{"medicine": item[0], "brand": item[1], "unit": unit, "quantity": quantity, "rate": rate, "final_cost": final}]
            
            return restock_invoice(supplier_name, items)
    return "Medicine not found"
        

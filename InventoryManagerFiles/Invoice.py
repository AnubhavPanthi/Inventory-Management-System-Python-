"""
Invoice.py
-----------

Generates invoice files for both sales and restocks. Each invoice is uniquely named
using timestamps to prevent overwriting.

Key Features:
- Creates structured invoice files with customer/supplier details.
- Records medicine name, brand, unit, quantity, price, discount, and final cost.
- Ensures invoices are stored in a dedicated folder for easy retrieval.

This module provides documentation of transactions, ensuring accountability and traceability.
"""
import datetime
#for purchase
def purchase_invoice(customer_name, items):
    changed_name = customer_name.replace(' ','_')
    filename = f"./Invoices/PurchaseBy-{changed_name}-On-{datetime.datetime.now().strftime('%d-%m-%Y_%H-%M-%S')}.txt"
#generate a new file as an invoice
    with open(filename, 'w') as w:
        w.write('The MedStore\n')
        w.write('Purchase has been made\n')
        w.write(f'Customer: {customer_name}\n')
        w.write(f"Date of Purchase: {datetime.datetime.now().strftime('%d-%m-%Y')}\n")
        w.write('-' * 100 + '\n')
#to write the cost in the purchase invoice
        final = 0
        for item in items:
            w.write(f"{item['medicine']} {item['brand']} | {item['unit']} | Quantity: {item['quantity']} | Price: Rs.{item['price']} Discount: Rs.{item['discount']} | Total: Rs.{item['final_cost']}\n")
            final += item['final_cost']

        w.write('-' * 100  + '\n')
        w.write(f'Final: Rs.{final}\n')

    return filename
#for restock
def restock_invoice(supplier_name, items):
    filename = f"./Invoices/RestockOn-{datetime.datetime.now().strftime('%d-%m-%Y_%H-%M-%S')}.txt"
    with open(filename, 'w') as w:
        w.write('The MedStore\n')
        w.write('Items have been restocked\n')
        w.write(f'Supplier: {supplier_name}\n')
        w.write(f"Date of Restock: {datetime.datetime.now().strftime('%d-%m-%Y')}\n")
        w.write('-' * 100 + '\n')

        final = 0
        for item in items:
            w.write(f"{item['medicine']} {item['brand']} | {item['unit']} | Quantity: {item['quantity']} | Rate: Rs.{item['rate']} | Total: Rs.{item['final_cost']}\n")
            final += item['final_cost']

        w.write('-' * 100  + '\n')
        w.write(f'Final: Rs.{final}\n')
    return filename
                    

        
    
                    

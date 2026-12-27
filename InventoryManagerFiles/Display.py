"""
Display.py
-----------

Responsible for presenting inventory data in a user-friendly format. Converts raw
lists of inventory items into readable tables for the terminal.

Key Features:
- Formats inventory records into aligned columns.
- Displays medicine name, brand, quantity, price, and tablets per strip.
- Enhances usability by providing clear, structured output.

This module ensures that users can easily interpret the current state of inventory.
"""
def stock_display(stock_list):
    print('-' * 167)
#formatted strings have been used to implement a tabular structure
    print(f"|{'Medicine':<50}|{'Brand':<30}|{'Quantity':<20}|{'Price per Tablet':<20}|{'Price per Strip':<20}|{'Tablets per Strip':<20}|")
    print('-' * 167)
    for j in stock_list:
        print(f"|{j[0]:<50}|{j[1]:<30}|{j[2]:<20}|{j[3]:<20}|{j[4]:<20}|{j[5]:<20}|")
    print('=' * 167)

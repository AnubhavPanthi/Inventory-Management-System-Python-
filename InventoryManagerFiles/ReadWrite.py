"""
ReadWrite.py
-------------

Handles file operations for the MedStore System. Responsible for reading inventory
data from text files and writing updated data back after sales or restocks.

Key Features:
- Reads inventory records into lists for processing.
- Writes updated inventory back to the text file in structured format.
- Provides utility functions to ensure data consistency and integrity.

This module abstracts file handling, allowing other parts of the system to focus
on business logic without worrying about file I/O details.
"""
def data_read(file_path):
    readFile = []
    try:
        with open(file_path, 'r') as f:
            sales = f.readlines()
            for i in sales:
                replaceFile = i.replace('\n','').split(',')
                readFile.append(replaceFile)
            return readFile
    except FileNotFoundError:
        print("File not Found")
    except Exception:
        print("Error when reading the file")
    return readFile
'''
To write in the existing file, so we can update the inventory stock whenever a purchase is made.
Can also be used for updating the inventory when new stock has been purchased
'''

def data_write(file_path, stock_list):
    try:
        with open(file_path, 'w') as w:
            for item in stock_list:
                update = ','.join(item)
                w.write(update + '\n')
    except Exception:
        print("Error when writing in file")
        

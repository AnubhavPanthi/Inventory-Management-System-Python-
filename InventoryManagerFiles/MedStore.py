#to read the data from the file and convert it into a list
def data_read(file_path):
    readFile = []
    with open(file_path, 'r') as f:
        sales = f.readlines()
        for i in sales:
            replaceFile = i.replace('\n','').split(',')
            readFile.append(replaceFile)
        return readFile
#to display available stock in a formatted tabular manner 
def stock_display(stock_list):
    print('-' * 167)
    print(f"|{'Medicine':<50}|{'Brand':<30}|{'Quantity':<20}|{'Price per Tablet':<20}|{'Price per Strip':<20}|{'Tablets per Strip':<20}|")
    print('-' * 167)
    for j in stock_list:
        print(f"|{j[0]:<50}|{j[1]:<30}|{j[2]:<20}|{j[3]:<20}|{j[4]:<20}|{j[5]:<20}|")
    print('=' * 167)
storeInv = data_read('./Medicine Inventory.txt')
stock_display(storeInv)

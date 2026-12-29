import csv

# def product():
#     product_name=input("Enter the product name : ")

#     price=float(input("Enter the price of product : "))

#     quantity=int(input("Enter the Quantity : "))

#     return(product_name,price,quantity)

# product_1= product()
# product_2= product()
# product_3= product()

# with open ("products.csv","w",newline = "") as file:
#     writer = csv.writer(file)
#     writer.writerow(["Product","Price","Quantity"])
#     writer.writerow(product_1)
#     writer.writerow(product_2)
#     writer.writerow(product_3)

# with open ("products.csv","r") as file:
#     reader = csv.reader(file)

#     for row in reader:
#         print(row)

total = 0
with open ("products.csv","r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        x = float(row["Price"])
        y = int(row["Quantity"])
        total += x*y

print(total)
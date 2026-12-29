# name = input("Enter your name: ")
# age = int(input("Enter your age : "))

# with open ("user.txt","w") as file:
#     file.write(f"Name : {name}\n")
#     file.write(f"Age : {age}\n")
    
# with open ("user.txt","r") as file:
#     content = file.read()
# print(content)

# product_name = input("Enter the product name: ")
# price = float(input("Enter the price : "))

# with open ("products.txt","a") as file:

#     file.write(f"Product: {product_name} | Price: {price}\n")

# print ("-----------------------")

# with open ("products.txt","r") as file:
#     content = file.read()
# print(content)

try:
    with open("students.txt", "r") as file:
        content = file.read()
    print(content)

except FileNotFoundError:
    print("student File not found!")
import json
# name = input("Enter your name :")
# age = int(input("Enter your age :"))
# language = input("Enter your favorite language :")
# user = {
#     "name":name,
#     "age":age,
#     "language":language
# }
# with open("profile.json", "w") as file:
#     json.dump(user, file, indent=4)
# with open("profile.json", "r") as file:
#     user1 = json.load(file)
# print(user1["name"])
# print(user1["language"])
product = {
    "product_name":"Laptop",
    "price":1500,
    "details":{
        "Ram":16,
        "Storage":512
    }
}
with open ("product.json","w") as file:
    json.dump(product,file,indent = 4)

with open ("product.json","r") as file:
    product1=json.load(file)

print(product1["product_name"])
print(product1["price"])
print(product1["details"]["Ram"])
# import math
# x = float(input("Enter a number : "))
# print(math.sqrt(x))
# print(math.pow(x,2))
# import random

# number = random.randint(1,100)
# guess = int(input("Guess the number :")) 

# def random_game():
#     if guess == number:
#         print("Corroct")
#     else:
#         print("Wrong")

# random_game()
# while number != guess:
#     print("1.Try again")
#     print("2.Show the number")
#     choose = int(input("Enter your choose : "))
#     if choose == 1:
#         number = random.randint(1,100)
#         guess = int(input("Guess the number :"))
#         random_game()
#     elif choose == 2:
#         print(number)
#         break
#     else:
#         print("Invalid choose")

import requests

response = requests.get("https://chatgpt.com")

print(response.status_code)
print(response.json())
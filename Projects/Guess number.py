import random
y = random.randint(1,10)

x = int(input("Guess the number (1-10):"))

while x != y:
    if x == y+1 or x == y-1:
        print("you are close!")
    else: 
        print("Try again")
    x = int(input("Guess again:"))

print("Corroct!You win!")
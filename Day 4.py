age = int(input("Enter your age:"))
if age <= 0:
    print("Invalid age!")
elif age < 13:
    print("You are a child")
elif 13 <= age <= 17:
    print("You are a teenager")
else:
    print("You are an adult")

name = input("who are you?")
if name == "Ahmad":
    print("You are the best!")
else:
    print("You are a loser!")
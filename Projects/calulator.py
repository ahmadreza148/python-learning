while p == "no":
    x = int(input("Enter the first number:"))
    y = int(input("Enter the second number:"))
    a = input("What operation you want?")
    if a == "+":
        print(x+y)
    elif a == "-":
        print(x-y)
    elif a == "/":
        if y != 0:
            print(x/y)
        else:
            print("you can't divide on 0")
    elif a == "*":
        print(x*y)
    elif a == "**":
        print(x**y)
    elif a == "//":
        if y != 0:
            print(x//y)
        else:
            print("you can't divide on 0")
    elif a == "%":
        if y != 0:
            print(x % y)
        else:
            print("you can't divide on 0")
    else:
        print("Invalid operation")
  

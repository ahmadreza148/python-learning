# try:
#     x = float(input("Enter a number : "))
#     print(100 / x)
# except ValueError:
#     print("Please Enter a valid number")
# except ZeroDivisionError:
#     print("You can't diviade on zero")


# x = float(input("Enter number 1 : "))
# y = float(input("Enter number 2 : "))
# z = input("opreation?")
# try:
#     if z == "+":
#         print(x+y)
#     elif z == "-":
#         print(x-y)
#     elif z == "/":
#         print(x/y)
#     elif z == "*":
#         print(x*y)
#     else : 
#         print("Invalid operation")

# except ValueError:
#     print("Please enter a value number")
# except ZeroDivisionError:
#     print("You can not divide on zero")

def get_valid_score():

    try:
        score = float(input("Please enter your score :"))
        if score > 20 or score < 0:
            print("Invalid score")
            return None
        print(f"Your score is : {score}")
        return score
    except ValueError:
        print("Plaese enter a valid number")
        return None
    
get_valid_score()


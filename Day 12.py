# def square(x):
#     return x*x
# print(square(5))

# def calucate(a,b):
#     return a+b , a-b , a*b
# jam , menha , zarb = calucate(8,2)
# print(jam)
# print(menha)
# print(zarb)

def calucate_average():
    a = float(input("Enter 1th grade"))
    b = float(input("Enter 2th grade"))
    c = float(input("Enter 3th grade"))
    return (a+b+c)/3

average = calucate_average()

def check_status(average):
    if average >= 18 and average <= 20 :
        return "Exellent"
    elif average >=15 and average < 18:
        return "Very good"    
    elif average >=10 and average < 15:
        return "Passed"   
    elif average >=0 and average < 10:
        return "Failed"
    else:
        return "Invalid Average"

status = check_status(average)

print(f"Average : {average}")
print(f"status : {status}")
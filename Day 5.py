#x = 120
#while x > 2:
    #print(x)
    #x = x / 2

#first exercise
# for i in range(1,11):
    #print(i)

#second exercise
#y = int(input("Enter a number"))
#for i in range(1,y+1):
    #print(i)

#third exersice
#total = 0
#for i in range(1,101):
    #total = total + i
#print(total)

#project
x = int(input("Enter a number:"))
total = 0
for i in range(1,x+1):
    if i % 2 == 0:
        total += i
print(total)
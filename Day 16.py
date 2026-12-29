x = input("enter line 1 :")
y = input("enter line 2 :")
z = input("enter line 3 :")

print("---------MY Diary---------- ")
with open("diary.txt","w") as file:
    file.write(f"{x}\n{y}\n{z}\n")
with open("diary.txt","r") as file:
    content = file.readlines()
lines_count = len(content)
print(f"Your diary has {len} lines")
    
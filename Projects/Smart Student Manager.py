print("========== STUDENT REPORT ==========\n\n")
name = input("Please enter your name :")
if not name.strip():
    print("Please enter your name !")
    exit()
age = int(input("Please enter your age :"))
if age <= 0:
    print("Invalid age")
    exit()
subject = input("Please enter your subject :")
grade_1 = float(input("Please enter your grade 1 scores :"))
grade_2 = float(input("Please enter your grade 2 scores :"))
grade_3 = float(input("Please enter your grade 3 scores :"))
if not (0 <= grade_1 <= 20 and 0 <= grade_2 <= 20 and 0 <= grade_3 <= 20):
    print("Invalid score")
    exit()
print()
print(f"Grade_1 :{grade_1}")
print(f"Grade_2 :{grade_2}")
print(f"Grade_3 :{grade_3}")
print()
Average = ((grade_1 + grade_2 + grade_3) / 3)
print(f"Average is {Average:.2f}")
if Average >= 10:
    print("Status : PASSED")
else:
    print("FAIL")
if 20 >= Average >= 18:
    print("Level: Excellent")
elif 18 > Average >= 15:
    print("Level : Very good")
elif 15 > Average >= 12:
    print("Level :good")
elif 12 > Average >= 10:
    print("Level :pass")
else:
    print("Failed")
print()
print("====================================")
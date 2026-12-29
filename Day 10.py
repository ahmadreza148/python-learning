# language = "Artificial Intelligence"
# print(language[0])
# print(language[-1])
# print(language[0:10])
# print(len(language))

# username = input("Enter your username: ").strip().lower()

# print(username)


# message = "I am learning Python programming"
# if "Python" in message:
#     print("Python found!")
# if message.startswith("I") :
#     print("your messege start whith I")
# print(message.count("a"))

# sentence = "AI is changing the world"
# words = sentence.split()
# print(len(words))


email = input("Please enter your email: ")
email = email.strip().lower()

if "@" in email and email.endswith(".com"):
    pass
else:
    print("Your email is wrong!")

print(email)
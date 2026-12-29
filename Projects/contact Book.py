contacts = {}

def add_contact():
    x = input("Enter the name of contact: ")
    y = input("Enter the number of contact: ")
    return x, y


def show_contacts():

    print("========== CONTACT LIST ==========\n")

    if not contacts:
        print("No contacts found!")

    else:
        for key, value in contacts.items():
            print(f"Name: {key} | Phone: {value}")

    print("\n================================")

def search_contact():
    find = input("Enter the name you want to find : ")
    if find in contacts:
        print("contact found !")
        print(f"Name: {find}")
        print(f"Phone: {contacts[find]}")
    else:
        print("contact not found !")

def delete_contact():
    name = input("Enter the name you want to delete: ")

    if name in contacts:
        contacts.pop(name)
        print("Contact deleted successfully!")

    else:
        print("Contact not found!")

while True:
    print("1. Add Contact")
    print("2. Show Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name1, phone = add_contact()
        contacts[name1] = phone
    elif choice == "2":
        show_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("you exit!")
        break
    else:
        print("Invalid coice!")
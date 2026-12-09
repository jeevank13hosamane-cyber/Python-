<<<<<<< HEAD
def display_menu():
    print('\nContact Book Menu:')
    print('1. Add Contact')
    print('2. View Contact')
    print('3. Edit Contact')
    print('4. Delete Contact')
    print('5. List All Contacts')
    print('6. Exit')
def add_contact(contact_book):
    name=input("Enter the name : ")
    phone=input("Enter the phone number : ")
    email=input("Enter the email : ")
    address=input("Enter the address : ")
    if name in contact_book:
        print('Contact already exists!')
    else:
        contact_book[name] = {
	        "phone": phone,
	        "email": email,
	        "address": address
        }
        print("Contact added successfully!")
def view_contact(contact_book):
    name=input("Enter the name : ")
    if name in contact_book:
        print(f'Name: {name}')
        print(f"Phone: {contact_book[name]['phone']}")
        print(f"Email: {contact_book[name]['email']}")
        print(f"Address: {contact_book[name]['address']}")
    else:
        print('Contact not found!')

def edit_contact(contact_book):
    contact_name=input("Enter the name : ")
    if contact_name in contact_book:
        phone=input("Enter the phone number : ")
        email=input("Enter the email : ")
        address=input("Enter the address : ")
        contact_book[contact_name] = {
	        "phone": phone,
	        "email": email,
	        "address": address
        }
        print("Contact updated successfully!")
    else:
        print("Contact not found!")

def delete_contact(contact_book):
    name=input("Enter the name : ")
    if name in contact_book:
        del contact_book[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found!")
def list_all_contacts(contact_book):
    if contact_book:
        for name, details in contact_book.items():
            print(f"Name: {name}")
            for key, value in details.items():
                print(f"{key.capitalize()}: {value}")
            print()
    else:
        print("No contacts available.")

contact_book={}
while True:
    display_menu()
    c=int(input())
    if c==1:
        add_contact(contact_book)
    elif c==2:
        view_contact(contact_book)
    elif c==3:
        edit_contact(contact_book)
    elif c==4:
        delete_contact(contact_book)
    elif c==5:
        list_all_contacts(contact_book)
    elif c==6:
        break
    else:
        print('Invalid choice. Please try again.')
=======
def display_menu():
    print('\nContact Book Menu:')
    print('1. Add Contact')
    print('2. View Contact')
    print('3. Edit Contact')
    print('4. Delete Contact')
    print('5. List All Contacts')
    print('6. Exit')
def add_contact(contact_book):
    name=input("Enter the name : ")
    phone=input("Enter the phone number : ")
    email=input("Enter the email : ")
    address=input("Enter the address : ")
    if name in contact_book:
        print('Contact already exists!')
    else:
        contact_book[name] = {
	        "phone": phone,
	        "email": email,
	        "address": address
        }
        print("Contact added successfully!")
def view_contact(contact_book):
    name=input("Enter the name : ")
    if name in contact_book:
        print(f'Name: {name}')
        print(f"Phone: {contact_book[name]['phone']}")
        print(f"Email: {contact_book[name]['email']}")
        print(f"Address: {contact_book[name]['address']}")
    else:
        print('Contact not found!')

def edit_contact(contact_book):
    contact_name=input("Enter the name : ")
    if contact_name in contact_book:
        phone=input("Enter the phone number : ")
        email=input("Enter the email : ")
        address=input("Enter the address : ")
        contact_book[contact_name] = {
	        "phone": phone,
	        "email": email,
	        "address": address
        }
        print("Contact updated successfully!")
    else:
        print("Contact not found!")

def delete_contact(contact_book):
    name=input("Enter the name : ")
    if name in contact_book:
        del contact_book[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found!")
def list_all_contacts(contact_book):
    if contact_book:
        for name, details in contact_book.items():
            print(f"Name: {name}")
            for key, value in details.items():
                print(f"{key.capitalize()}: {value}")
            print()
    else:
        print("No contacts available.")

contact_book={}
while True:
    display_menu()
    c=int(input())
    if c==1:
        add_contact(contact_book)
    elif c==2:
        view_contact(contact_book)
    elif c==3:
        edit_contact(contact_book)
    elif c==4:
        delete_contact(contact_book)
    elif c==5:
        list_all_contacts(contact_book)
    elif c==6:
        break
    else:
        print('Invalid choice. Please try again.')
>>>>>>> 54916b8d8f600711baa95ffd47d98c0224fe4bbe

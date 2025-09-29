import json
import os

file_name = 'book.json'

# Load contacts from file
def load_contacts():
    if os.path.exists(file_name):
        with open(file_name, 'r') as file:
            return json.load(file)
    return []

# Save contacts to file
def save_contacts(contacts):
    with open(file_name, 'w') as file:  #
        json.dump(contacts, file, indent=4)

# Add contact
def add_contact():
    name = input('Enter the name: ')
    Phone = input('Enter the Phone Number: ')
    Email = input('Enter the email: ')

    contacts = load_contacts()
    contacts.append({'name': name, 'Phone': Phone, 'Email': Email})
    save_contacts(contacts)
    print(f'Contact {name} added successfully!')

# View all contacts
def view_contacts():
    contacts = load_contacts()
    if not contacts:
        print('No contacts found')
    else:
        for c in contacts:
            print(f"Name: {c['name']}, Phone: {c['Phone']}, Email: {c['Email']}")

# Search contact
def search_contact():
    name = input('Enter name to search: ')
    contacts = load_contacts()
    found = False
    for c in contacts:
        if c['name'].lower() == name.lower():
            print(f"Name: {c['name']}, Phone: {c['Phone']}, Email: {c['Email']}")
            found = True
    if not found:
        print("Contact not found!")

# Main menu
while True:
    print("\n1. Add Contact\n2. View Contacts\n3. Search Contact\n4. Exit")
    choice = input("Enter choice: ")

    if choice == '1':
        add_contact()
    elif choice == '2':
        view_contacts()
    elif choice == '3':
        search_contact()
    elif choice == '4':
        break
    else:
        print("Invalid choice!")





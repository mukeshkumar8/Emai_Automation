import json

CONTACTS_FILE = "contacts.json"

# Add contact
def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone: ")
    email = input("Enter Email: ")

    # Read existing contacts
    try:
        with open(CONTACTS_FILE, "r") as file:
            contacts = json.load(file)
    except FileNotFoundError:
        contacts = []

    # Add new contact
    contacts.append({"name": name, "phone": phone, "email": email})

    # Save to JSON
    with open(CONTACTS_FILE, "w") as file:
        json.dump(contacts, file, indent=4)

    print(f"{name} added successfully!")

# View all contacts
def view_contact():
    try:
        with open(CONTACTS_FILE, "r") as file:
            contacts = json.load(file)
        if not contacts:
            print("No contacts found.")
            return
            i=1
            for contact in contacts:
                print(f"{i}. {contact['name']} | {contact['phone']} | {contact['email']}")
                i+=1
    except FileNotFoundError:
        print("No contacts found.")

# Search contact by name
def search_contact():
    try:
        with open(CONTACTS_FILE, "r") as file:
            contacts = json.load(file)
    except FileNotFoundError:
        print("No contacts found.")
        return

    name = input("Enter name to search: ")
    found = False
    for contact in contacts:
        if contact['name'] == name:
            

            print(f"Found: {contact['name']} | {contact['phone']} | {contact['email']}")
            found = True
    if not found:
        print(f"No contact found with name '{name}'.")

# Delete contact by name
def delete_contact():
    try:
        with open(CONTACTS_FILE, "r") as file:
            contacts = json.load(file)
    except FileNotFoundError:
        print("No contacts found.")
        return

    name = input("Enter name to delete: ")
    new_contacts = [c for c in contacts if c['name'].lower() != name.lower()]

    if len(new_contacts) == len(contacts):
        print(f"No contact found with name '{name}'.")
    else:
        with open(CONTACTS_FILE, "w") as file:
            json.dump(new_contacts, file, indent=4)
        print(f"{name} deleted successfully!")

# Main menu
def main():
    while True:
        print("\n1. Add contact\n2. View contact\n3. Search contact\n4. Delete contact\n5. Exit")
        choice = input("choose option: ")
        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contact()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            delete_contact()
        elif choice == '5':
            print("Exiting program...")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()



import json
import pandas as pd

items_file = 'Grocery.json'


# Load & save data

def load_items():
    try:
        with open(items_file, 'r') as f:
            return json.load(f)
    except:
        return []


def save_items(items):
    with open(items_file, 'w') as f:
        json.dump(items, f, indent=4)


# add item

def add_item(name, category, quantity, price):
    items = load_items()
    items.append({
        'name': name,
        'category': category,
        'quantity': quantity,
        'price': price
    })

    save_items(items)
    print(f'{name} added successful!!!')


# ----- Delete Item------
def delete_item(name):
    items = load_items()
    items = [item for item in items if item['name'].lower() != name.lower()]
    save_items(items)
    save_items(items)
    print(f'{name} deleted successful!!!')


def update_item(name, quantity=None, price=None):
    items = load_items()
    found = False
    for item in items:
        if item['name'].lower() == name.lower():
            if quantity is not None:
                item['quantity'] = quantity
            if price is not None:
                item['price'] = price
            found = True

    save_items(items)
    if found:
        print(f'{name} updated successful!!!!!')
    else:
        print(f'{name} not found!!!!')


def generate_bill():
    items = load_items()
    if not items:
        print('No items to generate bill!!')
        return

    df = pd.DataFrame(items)
    df['Total'] = df['quantity'] * df['price']
    total_amount = df['Total'].sum()
    df.loc[len(df.index)] = ['', '', '', 'Total Amount', total_amount]
    df.to_excel('Monthly_bill.xlsx', index=False)
    print("Excel bill generate successful! Check 'Monthly_Bill.xlsx'")


# ---------Show Item-----------

def show_items():
    def show_items():
        items = load_items()
        if not items:
            print("No items found!")
            return
        print("\nCurrent Items:")
        for item in items:
            print(f"{item['name']} | {item['category']} | {item['quantity']} | {item['price']}")


# -----------Main Menu---------
def main():
    while True:
        print("\n===== Grocery Manager =====")
        print("1. Add Item")
        print("2. Delete Item")
        print("3. Update Item")
        print("4. Show Items")
        print("5. Generate Excel Bill")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter item name: ")
            category = input("Enter category (Vegetable, Grocery, Oil, etc.)--")
            quantity = float(input("Enter quantity: "))
            price = float(input("Enter price per unit: "))
            add_item(name, category, quantity, price)
        elif choice == "2":
            name = input("Enter item name to delete: ")
            delete_item(name)
        elif choice == "3":
            name = input("Enter item name to update: ")
            quantity = input("Enter new quantity (leave blank to skip): ")
            price = input("Enter new price (leave blank to skip): ")
            update_item(name, float(quantity) if quantity else None, float(price) if price else None)
        elif choice == "4":
            show_items()
        elif choice == "5":
            generate_bill()
        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()


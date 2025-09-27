import csv
from datetime import datetime

FILENAME = 'expenses.csv'

def add_expense(amount, category):
    with open(FILENAME, 'a', newline='') as file:
        writer = csv.writer(file)
        today = datetime.now().strftime('%Y-%m-%d')
        writer.writerow([today, category, amount])
    print("Expense added!")

def show_monthly_report():
    monthly_data = {}
    with open(FILENAME, 'r') as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            date_str, _, amount = row
            month = date_str[:7]  # YYYY-MM
            monthly_data[month] = monthly_data.get(month, 0) + float(amount)
    print("Monthly Expenses:")
    for month, total in monthly_data.items():
        print(f"{month}: ₹{total}")

def show_category_report():
    category_data = {}
    with open(FILENAME, 'r') as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            _, category, amount = row
            category_data[category] = category_data.get(category, 0) + float(amount)
    print("Category-wise Expenses:")
    for category, total in category_data.items():
        print(f"{category}: ₹{total}")

def main():
    while True:
        print("\n1. Add Expense\n2. Monthly Report\n3. Category Report\n4. Exit")
        choice = input("Choose option: ")
        if choice == '1':
            amt = input("Amount: ")
            cat = input("Category: ")
            add_expense(amt, cat)
        elif choice == '2':
            show_monthly_report()
        elif choice == '3':
            show_category_report()
        elif choice == '4':
            print("Bye!")
            break
        else:
            print("Invalid input, try again.")

if __name__ == "__main__":
    main()

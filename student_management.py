import csv
import os
from datetime import datetime

filename = 'students.csv'
students = []


def load_data():
    global students
    if os.path.exists(filename):
        with open(filename, mode='r') as file:
            reader = csv.DictReader(file)
            students = [row for row in reader]
            for s in students:
                s['marks'] = float(s['marks'])
                if "date" not in s:
                    s["date"] = datetime.now().strftime("%Y-%m-%d")
                if "week" not in s:
                    s["week"] = datetime.now().strftime("%A")


def save_data():
    for s in students:
        if "date" not in s:
            s["date"] = datetime.now().strftime("%Y-%m-%d")
        if "week" not in s:
            s["week"] = datetime.now().strftime("%A")
    with open(filename, mode="w", newline="") as file:
        fieldnames = ["name", "marks", "date", "week"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)


def add_student():
    n = int(input("How many students you want to add? "))
    for i in range(n):
        name = input("Enter student name: ")
        marks = float(input("Enter marks: "))
        current_date = datetime.now()
        date_str = current_date.strftime("%Y-%m-%d")
        week_day = current_date.strftime("%A")
    students.append({
        "name": name,
        "marks": marks,
        "date": date_str,
        "week": week_day
    })
    print(f"{name} added on {date_str} ({week_day})")


save_data()


def view_students():
    if not students:
        print("No students yet.")
        return
    print("\nstudent list")
    for i, s in enumerate(students, 1):
        print(f"{i}. {s['name']} - {s['marks']} marks")


def update_marks():
    view_students()
    if not students:
        return
    idx = int(input("Enter student number to update: ")) - 1
    if 0 <= idx < len(students):
        new_marks = float(input("Enter new marks: "))
        students[idx]['marks'] = new_marks
        save_data()
        print('Marks updated!!!')

    else:
        print("Invalid Number")


def delete_student():
    view_students()
    if not students:
        return
    x = int(input("Enter Student Number to Delete: ")) - 1
    if 0 <= x < len(students):
        removed = students.pop(x)
        save_data()
        print(f"Removed {removed['name']}")
    else:
        print("Invalid Number")


def show_reports():
    if not students:
        print("No data to show report..")
        return
    total = sum(s['marks'] for s in students)
    avg = total / len(students)
    highest = max(students, key=lambda x: x['marks'])
    lowest = min(students, key=lambda x: x['marks'])
    print(f"\nAverage Marks: {avg:.2f}")
    print(f"Highest Mark: {highest['marks']} ({highest['name']})")
    print(f"Lowest Marks: {lowest['marks']} ({lowest['name']})")
    print('\nPass/Fail List:-')
    for s in students:
        result = "Pass" if s['marks'] >= 35 else 'Fail'


load_data()

while True:
    print("\n---Student Result System ---")
    print("1. Add Student")
    print("2. View Student")
    print("3. Delete Student")
    print("4. Update Marks")
    print("5. Show Report")
    print("6. Exit")

    choice = input("Enter choice:-")
    if choice == '1':
        add_student()
    elif choice == '2':
        view_students()
    elif choice == '3':
        delete_student()
    elif choice == '4':
        update_marks()
    elif choice == '5':
        show_reports()
    elif choice == '6':
        break
    else:
        print("Invalid choice, try again....")








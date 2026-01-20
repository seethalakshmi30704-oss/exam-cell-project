# Exam Cell Maintenance System

students = {}
subjects = {}
hall_allocation = {}

def add_student():
    roll_no = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    students[roll_no] = name
    print("Student added successfully!\n")

def add_subject():
    sub_code = input("Enter Subject Code: ")
    sub_name = input("Enter Subject Name: ")
    subjects[sub_code] = sub_name
    print("Subject added successfully!\n")

def allocate_hall():
    roll_no = input("Enter Roll Number: ")
    if roll_no in students:
        hall_no = input("Enter Hall Number: ")
        hall_allocation[roll_no] = hall_no
        print("Hall allocated successfully!\n")
    else:
        print("Student not found!\n")

def view_details():
    print("\n--- Student Details ---")
    for roll, name in students.items():
        print(f"Roll No: {roll}, Name: {name}")

    print("\n--- Subject Details ---")
    for code, sub in subjects.items():
        print(f"Subject Code: {code}, Subject Name: {sub}")

    print("\n--- Hall Allocation ---")
    for roll, hall in hall_allocation.items():
        print(f"Roll No: {roll}, Hall No: {hall}")
    print()

while True:
    print("==== Exam Cell Maintenance System ====")
    print("1. Add Student")
    print("2. Add Subject")
    print("3. Allocate Hall")
    print("4. View Details")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        add_subject()
    elif choice == '3':
        allocate_hall()
    elif choice == '4':
        view_details()
    elif choice == '5':
        print("Thank you! Exiting system.")
        break
    else:
        print("Invalid choice! Try again.\n")


# Student–Teacher Result Management System
# Console Based Python Project using File Handling

import os

# -------------------- FILE NAMES --------------------
STUDENT_FILE = "students.txt"
TEACHER_FILE = "teachers.txt"
RESULT_FILE = "results.txt"

# -------------------- GRADE FUNCTION --------------------
def calculate_grade(marks):
    avg = sum(marks) / len(marks)
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"

# -------------------- ADMIN FUNCTIONS --------------------
def add_student():
    usn = input("Enter USN: ")
    name = input("Enter Name: ")
    phone = input("Enter Phone: ")
    branch = input("Enter Branch: ")
    sem = input("Enter Semester: ")
    year = input("Enter Year: ")

    with open(STUDENT_FILE, "a") as f:
        f.write(f"{usn},{name},{phone},{branch},{sem},{year}\n")
    print("Student added successfully.")

def add_teacher():
    tid = input("Enter Teacher ID: ")
    name = input("Enter Name: ")
    phone = input("Enter Phone: ")
    subject = input("Enter Subject: ")

    with open(TEACHER_FILE, "a") as f:
        f.write(f"{tid},{name},{phone},{subject}\n")
    print("Teacher added successfully.")

def view_students():
    if not os.path.exists(STUDENT_FILE):
        print("No student records found.")
        return
    with open(STUDENT_FILE, "r") as f:
        print("\nUSN, Name, Phone, Branch, Sem, Year")
        print("----------------------------------")
        print(f.read())

# -------------------- TEACHER FUNCTIONS --------------------
def enter_marks():
    usn = input("Enter Student USN: ")
    sem = input("Enter Semester: ")
    n = int(input("Enter number of subjects: "))

    marks = []
    for i in range(n):
        m = int(input(f"Enter marks for subject {i+1}: "))
        marks.append(m)

    grade = calculate_grade(marks)

    with open(RESULT_FILE, "a") as f:
        f.write(f"{usn},{sem},{marks},{grade}\n")

    print("Marks entered successfully.")

# -------------------- STUDENT FUNCTIONS --------------------
def view_result():
    usn = input("Enter USN: ")
    sem = input("Enter Semester: ")

    found = False
    if not os.path.exists(RESULT_FILE):
        print("No results found.")
        return

    with open(RESULT_FILE, "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == usn and data[1] == sem:
                print("\n----- RESULT -----")
                print("USN:", data[0])
                print("Semester:", data[1])
                print("Marks:", data[2])
                print("Grade:", data[3])
                found = True

    if not found:
        print("Result not found.")

# -------------------- MENUS --------------------
def admin_menu():
    while True:
        print("\n--- ADMIN MENU ---")
        print("1. Add Student")
        print("2. Add Teacher")
        print("3. View Students")
        print("4. Back")
        ch = input("Enter choice: ")

        if ch == "1":
            add_student()
        elif ch == "2":
            add_teacher()
        elif ch == "3":
            view_students()
        elif ch == "4":
            break
        else:
            print("Invalid choice")

def teacher_menu():
    while True:
        print("\n--- TEACHER MENU ---")
        print("1. Enter Marks")
        print("2. Back")
        ch = input("Enter choice: ")

        if ch == "1":
            enter_marks()
        elif ch == "2":
            break
        else:
            print("Invalid choice")

def student_menu():
    while True:
        print("\n--- STUDENT MENU ---")
        print("1. View Result")
        print("2. Back")
        ch = input("Enter choice: ")

        if ch == "1":
            view_result()
        elif ch == "2":
            break
        else:
            print("Invalid choice")

# -------------------- MAIN PROGRAM --------------------
def main():
    while True:
        print("\n=== STUDENT–TEACHER RESULT MANAGEMENT SYSTEM ===")
        print("1. Admin Login")
        print("2. Teacher Login")
        print("3. Student Login")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            admin_menu()
        elif choice == "2":
            teacher_menu()
        elif choice == "3":
            student_menu()
        elif choice == "4":
            print("Exiting system...")
            break
        else:
            print("Invalid choice")

main()
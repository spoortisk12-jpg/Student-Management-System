import csv

# Read student records
def read_students():
    try:
        with open("students.csv", "r", newline="") as file:
            return list(csv.reader(file))
    except FileNotFoundError:
        return []

# Save student records
def write_students(students):
    with open("students.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(students)

# Add student
def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    students = read_students()
    students.append([sid, name, age, course])
    write_students(students)
    print("Student added successfully!")

# Display students
def display_students():
    students = read_students()

    if not students:
        print("No student records found!")
    else:
        for s in students:
            print(s)

# Search student
def search_student():
    sid = input("Enter Student ID: ")
    students = read_students()

    for s in students:
        if s[0] == sid:
            print("Student Found:", s)
            return

    print("Student not found!")

# Update student
def update_student():
    sid = input("Enter Student ID: ")
    students = read_students()

    for s in students:
        if s[0] == sid:
            s[1] = input("Enter New Name: ")
            s[2] = input("Enter New Age: ")
            s[3] = input("Enter New Course: ")
            write_students(students)
            print("Student updated successfully!")
            return

    print("Student not found!")

# Delete student
def delete_student():
    sid = input("Enter Student ID: ")
    students = read_students()
    new_students = [s for s in students if s[0] != sid]

    if len(new_students) < len(students):
        write_students(new_students)
        print("Student deleted successfully!")
    else:
        print("Student not found!")

# Main menu
def main():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
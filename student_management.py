def delete_student():
    sid = input("Enter Student ID: ")
    students = read_students()

    new_students = [s for s in students if s[0] != sid]

    if len(new_students) < len(students):
        write_students(new_students)
        print("Student deleted successfully!")
    else:
        print("Student not found!")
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
def search_student():
    sid = input("Enter Student ID to search: ")

    students = read_students()

    for s in students:
        if s[0] == sid:
            print("Student Found:", s)
            return

    print("Student not found!")
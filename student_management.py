students = []

while True:
    print("\nStudent Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete student")
    print("5. Exit")


    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        students.append(name)
        print("Student added successfully!")

    elif choice == "2":
        print("Students List:")
        for student in students:
            print(student)

    elif choice == "3":
        search_name = input("Enter student name to search: ")

        if search_name in students:
            print("Student found!")
        else:
            print("Student not found!")

    elif choice == "4":
        delete_name = input("enter student name to delete: ")
        if delete_name in students:
            students.remove(delete_name)
            print("student name deleted successfully! ")
        else:
            print("student not found!")
    elif choice == "5":
        print("Thank you for using Student Management System")
        break
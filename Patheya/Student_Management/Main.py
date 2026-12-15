from Management import StudentManagement

sm = StudentManagement()

while True:

    print("\nSTUDENT MANAGEMENT SYSTEM")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    try:
        choice=int(input("Enter your choice: "))

        match choice:
            case 1:
                sm.add_student()

            case 2:
                sm.display_students()

            case 3:
                sm.update_student()

            case 4:
                sm.delete_student()

            case 5:
                print("Exit")
                break

            case _:
                print("Invalid choice!")

    except ValueError:
        print("Please enter a valid choice.")

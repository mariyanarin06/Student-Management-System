import students

# Create database table
students.create_table()


def menu():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            students.add_student()

        elif choice == "2":
            students.view_students()

        elif choice == "3":
            students.search_student()

        elif choice == "4":
            students.update_student()

        elif choice == "5":
            students.delete_student()

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice. Please try again.")


menu()
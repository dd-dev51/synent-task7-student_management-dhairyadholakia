from operations import add_student, view_students, update_student, delete_student


def show_menu():
    print("\n" + "═" * 40)
    print("   🎓 STUDENT MANAGEMENT SYSTEM")
    print("═" * 40)
    print("  1. Add Student")
    print("  2. View All Students")
    print("  3. Update Student")
    print("  4. Delete Student")
    print("  5. Exit")
    print("═" * 40)


def main():
    print("\n👋 Welcome to Student Management System!")

    while True:
        show_menu()
        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("\n👋 Goodbye! See you next time!\n")
            break
        else:
            print("\n⚠️  Invalid choice! Please enter a number between 1-5.")


if __name__ == "__main__":
    main()
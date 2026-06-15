from student import Student
from storage import load_from_csv, save_to_csv, save_to_json


# ─── Add Student ──────────────────────────────────────────
def add_student():
    print("\n--- Add New Student ---")
    student_id = input("Enter Student ID   : ")
    name       = input("Enter Name         : ")
    age        = input("Enter Age          : ")
    grade      = input("Enter Grade        : ")
    email      = input("Enter Email        : ")

    students = load_from_csv()

    # Check if ID already exists
    for s in students:
        if s.student_id == student_id:
            print(f"\n❌ Student with ID '{student_id}' already exists!")
            return

    new_student = Student(student_id, name, age, grade, email)
    students.append(new_student)

    save_to_csv(students)
    save_to_json(students)

    print(f"\n✅ Student '{name}' added successfully!")


# ─── View All Students ────────────────────────────────────
def view_students():
    print("\n--- All Students ---")
    students = load_from_csv()

    if not students:
        print("❌ No students found!")
        return

    print(f"\n{'─' * 70}")
    for student in students:
        print(student)
    print(f"{'─' * 70}")
    print(f"Total Students: {len(students)}")


# ─── Update Student ───────────────────────────────────────
def update_student():
    print("\n--- Update Student ---")
    student_id = input("Enter Student ID to update: ")

    students = load_from_csv()
    found = False

    for student in students:
        if student.student_id == student_id:
            found = True
            print(f"\nCurrent Details: {student}")
            print("\nEnter new details (press Enter to keep current value):")

            new_name  = input(f"New Name  [{student.name}]  : ").strip()
            new_age   = input(f"New Age   [{student.age}]   : ").strip()
            new_grade = input(f"New Grade [{student.grade}] : ").strip()
            new_email = input(f"New Email [{student.email}] : ").strip()

            # Only update if user typed something
            if new_name:
                student.name = new_name
            if new_age:
                student.age = new_age
            if new_grade:
                student.grade = new_grade
            if new_email:
                student.email = new_email

            save_to_csv(students)
            save_to_json(students)

            print(f"\n✅ Student '{student_id}' updated successfully!")
            break

    if not found:
        print(f"\n❌ Student with ID '{student_id}' not found!")


# ─── Delete Student ───────────────────────────────────────
def delete_student():
    print("\n--- Delete Student ---")
    student_id = input("Enter Student ID to delete: ")

    students = load_from_csv()
    found = False

    for student in students:
        if student.student_id == student_id:
            found = True
            print(f"\nFound: {student}")
            confirm = input("Are you sure you want to delete? (yes/no): ").strip().lower()

            if confirm == "yes":
                students.remove(student)
                save_to_csv(students)
                save_to_json(students)
                print(f"\n✅ Student '{student_id}' deleted successfully!")
            else:
                print("\n❌ Delete cancelled!")
            break

    if not found:
        print(f"\n❌ Student with ID '{student_id}' not found!")
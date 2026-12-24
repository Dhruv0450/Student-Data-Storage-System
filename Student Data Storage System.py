
import json
import os

FILE_NAME = "students.json"


def load_students():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Could not read student data.")
        return []


def save_students(students):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


def add_student():
    print("\n===== ADD STUDENT =====")

    students = load_students()

    roll_no = input("Enter roll number: ").strip()

    if not roll_no:
        print("Roll number cannot be empty.")
        return

    for student in students:
        if student["roll_no"] == roll_no:
            print("This roll number already exists.")
            return

    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    try:
        marks = float(input("Enter marks (0-100): "))

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return

    except ValueError:
        print("Please enter valid numeric marks.")
        return

    student = {
        "roll_no": roll_no,
        "name": name,
        "marks": marks
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")


def view_students():
    print("\n===== ALL STUDENTS =====")

    students = load_students()

    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\nRoll Number:", student["roll_no"])
        print("Name:", student["name"])
        print("Marks:", student["marks"])


def search_student():
    print("\n===== SEARCH STUDENT =====")

    students = load_students()

    roll_no = input("Enter roll number: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student found!")
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            return

    print("Student not found.")


def update_student():
    print("\n===== UPDATE STUDENT =====")

    students = load_students()

    roll_no = input("Enter roll number: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:

            name = input("Enter new name: ").strip()

            if not name:
                print("Name cannot be empty.")
                return

            try:
                marks = float(input("Enter new marks: "))

                if not 0 <= marks <= 100:
                    print("Marks must be between 0 and 100.")
                    return

            except ValueError:
                print("Invalid marks.")
                return

            student["name"] = name
            student["marks"] = marks

            save_students(students)

            print("Student updated successfully!")
            return

    print("Student not found.")


def delete_student():
    print("\n===== DELETE STUDENT =====")

    students = load_students()

    roll_no = input("Enter roll number: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            save_students(students)
            print("Student deleted successfully!")
            return

    print("Student not found.")


def calculate_average():
    print("\n===== STUDENT AVERAGE =====")

    students = load_students()

    if not students:
        print("No student records available.")
        return

    total_marks = sum(student["marks"] for student in students)
    average = total_marks / len(students)

    print("Total students:", len(students))
    print("Average marks:", round(average, 2))


def main():
    while True:
        print("\n========== STUDENT MANAGEMENT ==========")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Calculate Average")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            calculate_average()

        elif choice == "7":
            print("Thank you!")
            break

        else:
            print("Invalid choice. Try again.")


main()


# Full Name: Jessie B. Maralit
# Section: IV-BSIT A
# Activity: P5 - Student Information File System
# Date: November 24, 2026

from pathlib import Path

# Store students.txt in the same folder as this program.
FILE_PATH = Path(__file__).parent / "students.txt"


# Load saved student records.
def load_students():
    students = []

    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    students.append(data)

    except FileNotFoundError:
        print("No existing student file. Starting with empty records.")

    return students


# Save all records after updating student information.
def save_students(students):
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        for student in students:
            file.write("|".join(student) + "\n")


# Add one new record to the end of the file.
def append_student(student):
    with open(FILE_PATH, "a", encoding="utf-8") as file:
        file.write("|".join(student) + "\n")


# Add a new student.
def add_student(students):
    student_id = input("Enter Student ID: ").strip()

    if student_id == "" or "|" in student_id:
        print("Invalid Student ID.")
        return

    for student in students:
        if student[0] == student_id:
            print("Student ID already exists.")
            return

    name = input("Enter Full Name: ").strip()
    course = input("Enter Course/Section: ").strip()

    if name == "" or course == "":
        print("Name and course/section cannot be empty.")
        return

    if "|" in name or "|" in course:
        print("The | character is not allowed.")
        return

    try:
        average = float(input("Enter General Average: "))

        if not 0 <= average <= 100:
            print("Average must be between 0 and 100.")
            return

    except ValueError:
        print("Invalid average. Please enter a number.")
        return

    new_student = [
        student_id,
        name,
        course,
        str(average)
    ]

    append_student(new_student)
    students.append(new_student)

    print("Student added and saved successfully.")


# Display all student records.
def display_students(students):
    if len(students) == 0:
        print("No student records available.")
        return

    print("\n=== STUDENT RECORDS ===")

    for student in students:
        print("Student ID:", student[0])
        print("Full Name:", student[1])
        print("Course/Section:", student[2])
        print("General Average:", student[3])
        print("------------------------")

    print("Total Students:", len(students))


# Search for a student using their ID.
def search_student(students):
    student_id = input("Enter Student ID to search: ").strip()

    for student in students:
        if student[0] == student_id:
            print("\nStudent Found!")
            print("Student ID:", student[0])
            print("Full Name:", student[1])
            print("Course/Section:", student[2])
            print("General Average:", student[3])
            return

    print("Student ID not found.")


# Update an existing student's information.
def update_student(students):
    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student[0] == student_id:
            print("\nStudent Found!")
            print("Current Name:", student[1])
            print("Current Course/Section:", student[2])
            print("Current Average:", student[3])

            print("\nPress Enter to keep the current value.")

            name = input("Enter New Full Name: ").strip()
            course = input("Enter New Course/Section: ").strip()
            average_text = input("Enter New General Average: ").strip()

            if "|" in name or "|" in course:
                print("The | character is not allowed.")
                return

            if average_text != "":
                try:
                    average = float(average_text)

                    if not 0 <= average <= 100:
                        print("Average must be between 0 and 100.")
                        return

                except ValueError:
                    print("Invalid average. Please enter a number.")
                    return

            if name != "":
                student[1] = name

            if course != "":
                student[2] = course

            if average_text != "":
                student[3] = str(average)

            save_students(students)
            print("Student information updated successfully.")
            return

    print("Student ID not found.")


# Display the main menu.
def main():
    students = load_students()

    while True:
        print("\n=== STUDENT INFORMATION FILE SYSTEM ===")
        print("Prepared by: Jessie B. Maralit")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student by ID")
        print("4. Update Student Information")
        print("5. Exit")

        choice = input("Choose (1-5): ")

        if choice == "1":
            add_student(students)

        if choice == "2":
            display_students(students)

        if choice == "3":
            search_student(students)

        if choice == "4":
            update_student(students)

        if choice == "5":
            print("Thank you! Goodbye.")
            break

        if choice not in ("1", "2", "3", "4", "5"):
            print("Invalid menu selection. Try again.")


main()
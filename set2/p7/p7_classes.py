# Full Name: Jessie B. Maralit
# Section: IV-BSIT A
# Activity: P7 - Student Management System with Classes
# Date: December 3, 2026


# Subject represents a course taken by students.
class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def get_description(self):
        return f"{self.subject_code} - {self.subject_name}"


# Student represents an individual student and keeps the grade private.
class Student:
    def __init__(self, student_id, full_name, subject, grade):
        self.student_id = student_id
        self.full_name = full_name
        self.subject = subject
        self.__grade = 0  # Private attribute; use the methods below to access it.

        if not self.set_grade(grade):
            raise ValueError("Initial grade must be from 0 to 100.")

    # Getter: allows other code to read the private grade.
    def get_grade(self):
        return self.__grade

    # Setter: rejects invalid grades before saving them.
    def set_grade(self, new_grade):
        if (isinstance(new_grade, bool)
                or not isinstance(new_grade, (int, float))
                or not 0 <= new_grade <= 100):
            print("Invalid grade. Enter a number from 0 to 100.")
            return False

        self.__grade = new_grade
        return True

    # Update a student's name and grade without accepting bad data.
    def update_information(self, new_name, new_grade):
        if not isinstance(new_name, str) or not new_name.strip():
            print("Invalid name. Name cannot be empty.")
            return False

        if not self.set_grade(new_grade):
            return False

        self.full_name = new_name.strip()
        print(f"Student {self.student_id} updated successfully.")
        return True

    def display_information(self):
        print(f"Student ID: {self.student_id}")
        print(f"Full Name: {self.full_name}")
        print(f"Subject: {self.subject.get_description()}")
        print(f"Grade: {self.get_grade()}")
        print("------------------------------")


# Section groups Student objects into one school section.
class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    def add_student(self, student):
        if not isinstance(student, Student):
            raise TypeError("Only Student objects can be added.")
        self.students.append(student)

    def display_students(self):
        print(f"\n=== SECTION: {self.section_name} ===")
        for student in self.students:
            student.display_information()
        print(f"Total Students: {len(self.students)}")


def main():
    print("Prepared by: Jessie B. Maralit | IV-BSIT A")
    print("=== P7: STUDENT MANAGEMENT SYSTEM WITH CLASSES ===")

    python_subject = Subject("ELEC 4", "Python Programming")
    section = Section("IV-BSIT A")

    # Create at least three Student objects using the same Subject.
    jessie = Student("2026-001", "Jessie B. Maralit", python_subject, 90)
    nick = Student("2026-002", "Nick Perez", python_subject, 91)
    egie = Student("2026-003", "Egie Dela Cruz", python_subject, 94)

    for student in (jessie, nick, egie):
        section.add_student(student)

    print("\nBEFORE UPDATE:")
    section.display_students()

    # Invalid values are rejected; the previous grade stays unchanged.
    print("\nTEST INVALID GRADE FOR NICK:")
    nick.set_grade(105)
    print(f"Nick's grade after invalid update: {nick.get_grade()}")

    # Update one Student object, then display all students again.
    print("\nUPDATE ONE STUDENT:")
    nick.update_information("Nick Perez", 95)

    print("\nAFTER UPDATE:")
    section.display_students()


if __name__ == "__main__":
    main()

# Full Name: Jessie B. Maralit
# Section: IV-BSIT A
# Activity: P8 - Inheritance and Polymorphism
# Date: December 3, 2026


# Parent class: contains information shared by all people.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello! I am {self.name}, {self.age} years old.")


# Student inherits the name and age attributes from Person.
class Student(Person):
    def __init__(self, name, age, student_id, section):
        super().__init__(name, age)
        self.student_id = student_id
        self.section = section

    # Override the parent method with a student-specific introduction.
    def introduce(self):
        print(f"Student: {self.name}, {self.age} years old.")
        print(f"Student ID: {self.student_id} | Section: {self.section}")


# Teacher inherits from Person and adds teaching information.
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Override the same method with a teacher-specific introduction.
    def introduce(self):
        print(f"Teacher: {self.name}, {self.age} years old.")
        print(f"Subject: {self.subject}")


def main():
    print("Prepared by: Jessie B. Maralit | IV-BSIT A")
    print("=== P8: INHERITANCE AND POLYMORPHISM ===")
    print("Sample names and ages are for demonstration only.\n")

    # Different classes are stored together in a single list.
    people = [
        Person("Itachi Uchiha", 30),
        Student("Naruto Uzumaki", 21, "2026-002", "IV-BSIT A"),
        Teacher("Kakashi Hatake", 35, "Python Programming"),
    ]

    # Polymorphism: the same method call has different results.
    for person in people:
        person.introduce()
        print("-" * 40)


if __name__ == "__main__":
    main()


# Inheritance is demonstrated because Student and Teacher are child classes of Person.
# Both child classes use super().__init__() to receive the common name and age attributes.
# Each child class overrides introduce() to display information specific to its role.
# Polymorphism happens when the loop calls introduce() on different objects in one list,
# and Python runs the appropriate method for each object's class.

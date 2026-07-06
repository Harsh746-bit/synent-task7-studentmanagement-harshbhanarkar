"""
============================================================
                STUDENT MODULE
============================================================

Description:
Contains CRUD operations for student records.

Developer : Harsh Bhanarkar
Internship: Synent Technologies

============================================================
"""

from modules.database import load_students, save_students


def add_student():
    """Add a new student."""

    students = load_students()

    roll_no = input("Enter Roll Number: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            print("\nStudent with this Roll Number already exists.")
            return

    name = input("Enter Name: ").strip()
    age = input("Enter Age: ").strip()
    course = input("Enter Course: ").strip()
    cgpa = input("Enter CGPA: ").strip()

    student = {
        "roll_no": roll_no,
        "name": name,
        "age": age,
        "course": course,
        "cgpa": cgpa
    }

    students.append(student)
    save_students(students)

    print("\nStudent added successfully.")


def view_students():
    """Display all students."""

    students = load_students()

    if not students:
        print("\nNo student records found.")
        return

    print("\n" + "=" * 75)

    for student in students:
        print(f"Roll No : {student['roll_no']}")
        print(f"Name    : {student['name']}")
        print(f"Age     : {student['age']}")
        print(f"Course  : {student['course']}")
        print(f"CGPA    : {student['cgpa']}")
        print("-" * 75)


def search_student():
    """Search student by roll number."""

    students = load_students()

    roll_no = input("Enter Roll Number: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:

            print("\nStudent Found")
            print("-" * 30)
            print(f"Roll No : {student['roll_no']}")
            print(f"Name    : {student['name']}")
            print(f"Age     : {student['age']}")
            print(f"Course  : {student['course']}")
            print(f"CGPA    : {student['cgpa']}")
            return

    print("\nStudent not found.")


def update_student():
    """Update existing student."""

    students = load_students()

    roll_no = input("Enter Roll Number: ").strip()

    for student in students:

        if student["roll_no"] == roll_no:

            print("\nLeave blank to keep old value.\n")

            name = input(f"Name ({student['name']}): ").strip()
            age = input(f"Age ({student['age']}): ").strip()
            course = input(f"Course ({student['course']}): ").strip()
            cgpa = input(f"CGPA ({student['cgpa']}): ").strip()

            if name:
                student["name"] = name

            if age:
                student["age"] = age

            if course:
                student["course"] = course

            if cgpa:
                student["cgpa"] = cgpa

            save_students(students)

            print("\nStudent updated successfully.")
            return

    print("\nStudent not found.")


def delete_student():
    """Delete a student."""

    students = load_students()

    roll_no = input("Enter Roll Number: ").strip()

    for student in students:

        if student["roll_no"] == roll_no:

            students.remove(student)

            save_students(students)

            print("\nStudent deleted successfully.")
            return

    print("\nStudent not found.")
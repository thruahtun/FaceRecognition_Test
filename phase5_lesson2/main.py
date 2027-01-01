from database import create_database

from student import add_student
from classroom import add_class

from enrollments import (
    enroll_student,
    get_class_students,
    get_student_classes
)


def main():

    create_database()

    # Register Students
    add_student("ST001", "Student A", "a@example.com")
    add_student("ST002", "Student B", "b@example.com")
    add_student("ST003", "Student C", "c@example.com")

    # Create Classes
    add_class("CL001", "Python", "Teacher A")
    add_class("CL002", "Computer Vision", "Teacher B")
    add_class("CL003", "Machine Learning", "Teacher C")

    # Enroll Students
    enroll_student("ST001", "CL001")
    enroll_student("ST001", "CL002")

    enroll_student("ST002", "CL001")
    enroll_student("ST003", "CL002")

    print("\nPython Class Students:")

    students = get_class_students("CL001")

    for student_id, name in students:

        print(student_id, name)

    print("\nStudent A Classes:")

    classes = get_student_classes("ST001")

    for class_id, class_name in classes:

        print(class_id, class_name)


if __name__ == "__main__":
    main()
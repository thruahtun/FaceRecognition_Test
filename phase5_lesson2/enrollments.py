from database import connect


def enroll_student(student_id, class_id):

    with connect() as conn:

        cursor = conn.execute("""
            INSERT INTO enrollments (
                student_id,
                class_id
            )

            VALUES (?, ?)

            ON CONFLICT(student_id, class_id)
            DO NOTHING

        """, (student_id, class_id))

        return cursor.rowcount == 1


def get_class_students(class_id):

    with connect() as conn:

        rows = conn.execute("""
            SELECT
                s.student_id,
                s.name

            FROM students AS s

            INNER JOIN enrollments AS e

            ON s.student_id = e.student_id

            WHERE e.class_id = ?

            ORDER BY s.student_id

        """, (class_id,)).fetchall()

    return rows


def get_student_classes(student_id):

    with connect() as conn:

        rows = conn.execute("""
            SELECT
                c.class_id,
                c.class_name

            FROM classes AS c

            INNER JOIN enrollments AS e

            ON c.class_id = e.class_id

            WHERE e.student_id = ?

            ORDER BY c.class_id

        """, (student_id,)).fetchall()

    return rows
from database import connect

def add_student(student_id, name, email):

    with connect() as conn:

        cursor = conn.execute("""
            INSERT INTO students (
                student_id,
                name,
                email
            )

            VALUES (?, ?, ?)

            ON CONFLICT(student_id)
            DO NOTHING

        """, (student_id, name, email))

        return cursor.rowcount == 1


def get_students():

    with connect() as conn:

        rows = conn.execute("""
            SELECT student_id, name, email
            FROM students
            ORDER BY student_id
        """).fetchall()

    return rows
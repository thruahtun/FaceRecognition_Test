from database import connect


def add_class(class_id, class_name, teacher):

    with connect() as conn:

        cursor = conn.execute("""
            INSERT INTO classes (
                class_id,
                class_name,
                teacher
            )

            VALUES (?, ?, ?)

            ON CONFLICT(class_id)
            DO NOTHING

        """, (class_id, class_name, teacher))

        return cursor.rowcount == 1


def get_classes():

    with connect() as conn:

        return conn.execute("""
            SELECT class_id, class_name, teacher
            FROM classes
            ORDER BY class_id
        """).fetchall()
import sqlite3

from contextlib import contextmanager
from config import DB_NAME

@contextmanager
def connect():

    conn = sqlite3.connect(DB_NAME)

    try:

        conn.execute("PRAGMA foreign_keys = ON")

        with conn:
            yield conn

    finally:
        conn.close()


def create_database():

    with connect() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id TEXT PRIMARY KEY NOT NULL,
                name TEXT NOT NULL,
                email TEXT UNIQUE
            )
        """)


        conn.execute("""
            CREATE TABLE IF NOT EXISTS classes (
                class_id TEXT PRIMARY KEY NOT NULL,
                class_name TEXT NOT NULL,
                teacher TEXT NOT NULL
            )
        """)


        conn.execute("""
            CREATE TABLE IF NOT EXISTS enrollments (
                student_id TEXT NOT NULL,
                class_id TEXT NOT NULL,

                enrolled_at DATETIME
                    DEFAULT CURRENT_TIMESTAMP,

                PRIMARY KEY(student_id, class_id),

                FOREIGN KEY(student_id)
                    REFERENCES students(student_id),

                FOREIGN KEY(class_id)
                    REFERENCES classes(class_id)
            )
        """)


        conn.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                session_id INTEGER PRIMARY KEY AUTOINCREMENT,
                class_id TEXT NOT NULL,
                start_time TEXT NOT NULL,
                end_time TEXT NOT NULL,
                grace_minutes INTEGER NOT NULL DEFAULT 10
                    CHECK(grace_minutes >= 0),

                FOREIGN KEY(class_id)
                    REFERENCES classes(class_id)
            )
        """)

        print("Database created successfully.")








import sqlite3

from config import DB_NAME
from database import connect
from datetime import datetime

def create_attendance_table():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL,
                name TEXT NOT NULL,
                attendance_date TEXT NOT NULL,
                check_in_time TEXT NOT NULL,
                UNIQUE(student_id, attendance_date)
            )
        """
        )

def make_attendance(student_id, name, now=None):
    if not student_id:
        return False
    now = now if now is not None else datetime.now()

    with connect() as conn:
        cursor = conn.execute("""
            INSERT INTO attendance
            (student_id, name, attendance_date, check_in_time)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(student_id, attendance_date) DO NOTHING
        """, (student_id, name, now.strftime("%Y-%m-%d"),
              now.strftime("%H:%M:%S")))
        return cursor.rowcount == 1



from database import create_database
from attendance import create_attendance_table
from config import DB_NAME

if __name__ == "__main__":
    create_database()
    create_attendance_table()
    print(f"Database ready: {DB_NAME}")
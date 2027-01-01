"""Export attendance for a selected date (today by default)."""
import argparse
import csv
from datetime import date

import config
from database import connect
from attendance import create_attendance_table


def safe_cell(value):
    # Avoid interpreting potentially untrusted names/IDs as spreadsheet formulas.
    if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + value
    return value


def export_attendance(day=None):
    day = date.fromisoformat(day).isoformat() if day else date.today().isoformat()
    create_attendance_table()
    with connect() as conn:
        rows = conn.execute("""
            SELECT student_id, name, attendance_date, check_in_time
            FROM attendance WHERE attendance_date = ?
            ORDER BY check_in_time, student_id
        """, (day,)).fetchall()

    config.REPORT_DIR.mkdir(parents=True, exist_ok=True)
    file_path = config.REPORT_DIR / f"attendance_{day}.csv"

    with file_path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(["Student ID", "Name", "Date", "Check-in Time"])
        writer.writerows([safe_cell(cell) for cell in row] for row in rows)

    print(f"Exported {len(rows)} records to {file_path}")
    return file_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", help="YYYY-MM-DD; defaults to today")
    args = parser.parse_args()
    try:
        export_attendance(args.date)
    except ValueError as exc:
        parser.error(str(exc))

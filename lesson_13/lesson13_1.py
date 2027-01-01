from datetime import datetime, timedelta

def attendance_status(
        arrival_time, 
        start_time, 
        gray_minutes=10
        ):
    late_limit = start_time + timedelta(minutes=gray_minutes)

    if arrival_time <= late_limit:
        return "Present"
    else:
        return "Late"

start = datetime(2026, 12, 29, 9, 0)

arrival = datetime(2026, 12, 29, 9, 15)

status = attendance_status(
    arrival,
    start
)

print(status)
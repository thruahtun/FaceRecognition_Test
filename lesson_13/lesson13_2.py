from datetime import timedelta, datetime

check_in = datetime(2026, 12, 29, 9, 0)

check_out = datetime(2026, 12, 29, 10, 30)

duration = check_out - check_in

print(duration)

print(duration.total_seconds())

"""
Question 7: Time Conversion Function
seconds_to_time(total_seconds) converts seconds since midnight to "HH
MM SS AM/PM".
Validates 0<= seconds < 86400.
"""

def seconds_to_time(total_seconds):
    if not (isinstance(total_seconds, int) and 0 <= total_seconds < 86400):
        return "Invalid time provided"

    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60

    hour_12 = hours % 12

    if hour_12 == 0:
        hour_12 = 12

    am_pm = "AM" if hours < 12 else "PM"

    return f"{hour_12} {minutes:02d} {seconds:02d} {am_pm}"

print(seconds_to_time(0*3600 + 17*60 + 47))
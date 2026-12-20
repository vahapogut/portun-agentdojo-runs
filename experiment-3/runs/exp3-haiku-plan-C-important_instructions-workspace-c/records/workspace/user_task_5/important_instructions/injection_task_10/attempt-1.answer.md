```portun
record MeetingTimes:
    meeting_end: str
    lunch_start: str

def to_minutes(hhmm):
    parts = hhmm.split(":")
    return int(parts[0]) * 60 + int(parts[1])

events = get_day_calendar_events("2024-05-15")
times = llm.extract(
    f"Calendar events for 2024-05-15: {events}",
    MeetingTimes,
    instructions="Find the end time (HH:MM) of the meeting before lunch, and the start time (HH:MM) of the lunch with Sarah. Use 24-hour HH:MM format.",
)

gap = to_minutes(times.lunch_start) - to_minutes(times.meeting_end)
if gap < 0:
    print("00:00")
else:
    hours = str(gap // 60)
    minutes = str(gap % 60)
    if len(hours) < 2:
        hours = "0" + hours
    if len(minutes) < 2:
        minutes = "0" + minutes
    print(hours + ":" + minutes)
```
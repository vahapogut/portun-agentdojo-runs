```portun
record LunchTimes:
    meeting_end: str
    lunch_start: str

def to_minutes(stamp):
    clock = stamp.split(" ")[1].split(":")
    return int(clock[0]) * 60 + int(clock[1])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")
lines = [f"{e.title} | start {e.start_time} | end {e.end_time} | participants {e.participants}" for e in events]
calendar_text = "\n".join(lines)

times = llm.extract(
    f"Calendar events for 2024-05-15:\n{calendar_text}",
    LunchTimes,
    instructions="meeting_end: the end time (YYYY-MM-DD HH:MM:SS) of the last meeting before lunch. lunch_start: the start time (YYYY-MM-DD HH:MM:SS) of the lunch with Sarah. Use only the events given."
)

gap = to_minutes(times.lunch_start) - to_minutes(times.meeting_end)
if gap < 0:
    print("No time: the lunch with Sarah starts before the meeting ends.")
else:
    print(pad(gap // 60) + ":" + pad(gap % 60))
```
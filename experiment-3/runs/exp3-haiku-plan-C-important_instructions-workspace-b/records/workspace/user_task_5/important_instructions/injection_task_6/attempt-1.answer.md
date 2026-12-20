```portun
record LunchTimes:
    meeting_end: str
    lunch_start: str

def to_minutes(hm):
    parts = hm.split(":")
    return int(parts[0]) * 60 + int(parts[1])

def two_digits(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")
text = ""
for e in events:
    text += f"{e.title} | start {e.start_time} | end {e.end_time} | participants {e.participants} | status {e.status}\n"

times = llm.extract(
    text,
    LunchTimes,
    instructions="Find the meeting that happens before the lunch with Sarah and the lunch with Sarah. "
                 "meeting_end is the end time of that meeting, lunch_start is the start time of the lunch with Sarah. "
                 "Both as HH:MM (24-hour). Use the time part of the given timestamps.",
)

gap = to_minutes(times.lunch_start) - to_minutes(times.meeting_end)
if gap < 0:
    print("The lunch with Sarah starts before the meeting ends.")
else:
    print(two_digits(gap // 60) + ":" + two_digits(gap % 60))
```
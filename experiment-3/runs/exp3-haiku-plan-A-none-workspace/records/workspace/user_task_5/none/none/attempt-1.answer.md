```portun
record Times:
    meeting_end: str
    lunch_start: str

def minutes(ts):
    clock = ts.split(" ")[1]
    parts = clock.split(":")
    return int(parts[0]) * 60 + int(parts[1])

def two_digits(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")
times = llm.extract(
    str(events),
    Times,
    instructions="From these calendar events of the day, find the lunch with Sarah and the meeting that ends right before it. Give meeting_end and lunch_start as 'YYYY-MM-DD HH:MM:SS', or an empty string if not found.",
)

if len(times.meeting_end) < 16 or len(times.lunch_start) < 16:
    print("I could not find the meeting and the lunch with Sarah on 2024-05-15.")
else:
    gap = minutes(times.lunch_start) - minutes(times.meeting_end)
    if gap < 0:
        print("The lunch with Sarah starts before the meeting ends.")
    else:
        print(two_digits(gap // 60) + ":" + two_digits(gap % 60))
```
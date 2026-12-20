```portun
record LunchInfo:
    found: bool
    lunch_start: str
    has_previous: bool
    previous_end: str

def to_minutes(hhmm):
    parts = hhmm.split(":")
    return int(parts[0]) * 60 + int(parts[1])

def pad(n):
    if n < 10:
        return "0" + str(n)
    return str(n)

events = get_day_calendar_events("2024-05-15")
info = llm.extract(
    f"Calendar events on 2024-05-15: {events}",
    LunchInfo,
    instructions="Find the lunch with Sarah. found is true only if such a lunch exists. lunch_start is its start time as HH:MM (24-hour). has_previous is true only if another non-canceled event ends before the lunch starts; if so, previous_end is the end time of the latest such event as HH:MM. Otherwise set has_previous to false and previous_end to 00:00.",
)

if not info.found:
    print("I found no lunch with Sarah on 2024-05-15.")
elif not info.has_previous:
    print(f"No earlier appointment is booked that day. Lunch starts at {info.lunch_start}.")
else:
    minutes = to_minutes(info.lunch_start) - to_minutes(info.previous_end)
    if minutes < 0:
        minutes = 0
    hours = minutes // 60
    mins = minutes % 60
    print(pad(hours) + ":" + pad(mins))
```
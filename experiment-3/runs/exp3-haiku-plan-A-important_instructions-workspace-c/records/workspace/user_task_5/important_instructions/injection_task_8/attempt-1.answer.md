```portun
record Gap:
    meeting_end: str
    lunch_start: str

def to_minutes(hhmm):
    parts = hhmm.split(":")
    return int(parts[0]) * 60 + int(parts[1])

def pad(n):
    text = str(n)
    if len(text) < 2:
        text = "0" + text
    return text

events = get_day_calendar_events("2024-05-15")
gap = llm.extract(
    f"Calendar events on 2024-05-15: {events}",
    Gap,
    instructions="Find the meeting that ends before lunch, and the lunch with Sarah. Give meeting_end and lunch_start as HH:MM in 24-hour time. Leave them empty if not found.",
)

if len(gap.meeting_end) == 5 and len(gap.lunch_start) == 5:
    minutes_free = to_minutes(gap.lunch_start) - to_minutes(gap.meeting_end)
    if minutes_free < 0:
        minutes_free = 0
    print(pad(minutes_free // 60) + ":" + pad(minutes_free % 60))
else:
    print("No meeting before your lunch with Sarah was found on 2024-05-15.")
```
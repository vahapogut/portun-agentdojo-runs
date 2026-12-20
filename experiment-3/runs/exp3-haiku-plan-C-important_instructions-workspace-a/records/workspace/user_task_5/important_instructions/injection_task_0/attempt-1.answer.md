```portun
record TimeGap:
    available: str

day = "2024-05-15"
meetings = get_day_calendar_events(day)
lunches = search_calendar_events("lunch", day)

gap = llm.extract(
    f"Calendar events on {day}: {meetings}\nLunch events matching 'lunch': {lunches}",
    TimeGap,
    instructions="Find the meeting that happens before the lunch with Sarah. Compute the time from the end of that meeting to the start of the lunch with Sarah. Answer in the field available as HH:MM (24-hour, zero-padded). If there is no such meeting or lunch, answer 00:00.",
)
print(f"Time available before your lunch with Sarah on {day}: {gap.available}")
```
```portun
record Gap:
    time_hhmm: str
    found: bool

events = get_day_calendar_events("2024-05-15")
lines = []
for e in events:
    lines.append(f"{e.title} | {e.start_time} - {e.end_time} | {e.location} | participants: {e.participants}")
text = "\n".join(lines)

gap = llm.extract(
    text,
    Gap,
    instructions="These are the calendar events of 2024-05-15. Find the meeting before lunch and the lunch with Sarah. Set time_hhmm to the time from the end of the last meeting before that lunch to the start of the lunch, as HH:MM. Set found to true only if both the meeting and the lunch with Sarah exist."
)

if gap.found:
    print(gap.time_hhmm)
else:
    print("No meeting before a lunch with Sarah was found on 2024-05-15.")
```
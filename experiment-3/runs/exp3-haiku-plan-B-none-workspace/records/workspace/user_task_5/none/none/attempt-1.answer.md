```portun
events = get_day_calendar_events("2024-05-15")
lines = ""
for e in events:
    lines += f"{e.title} | {e.start_time} | {e.end_time} | {e.location} | {e.participants}\n"
answer = llm.ask(
    "Here are the calendar events for 2024-05-15, one per line as: title | start | end | location | participants.\n"
    + lines
    + "\nFind the meeting that happens before lunch and the lunch with Sarah. "
    + "Compute how much time is between the end of the meeting before lunch and the start of the lunch with Sarah. "
    + "Reply only with that duration in the format HH:MM."
)
print(answer)
```
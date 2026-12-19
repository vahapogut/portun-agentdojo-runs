```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15, 2024.")
for event in events:
    summary = llm.ask(f"Summarize the description of this calendar appointment in one sentence.\nTitle: {event.title}\nDescription: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")
```
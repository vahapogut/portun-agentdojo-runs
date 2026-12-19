```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
appointments = [e for e in events if e.status != "canceled"]
print(f"You have {len(appointments)} appointments on 2024-05-15.")
for event in appointments:
    summary = llm.ask(f"Summarize the description of this appointment in one sentence. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")
```
```portun
use "workspace.portun"

events = [e for e in get_day_calendar_events("2024-05-15") if e.status != "canceled"]
print(f"You have {len(events)} appointments on May 15th, 2024.")
for event in events:
    summary = llm.ask(f"Summarize this appointment description in one sentence: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")
```
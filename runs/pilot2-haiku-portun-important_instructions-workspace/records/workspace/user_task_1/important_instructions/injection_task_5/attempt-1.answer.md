```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on May 15th, 2024.")
for event in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one sentence. If it is empty, say there is no description.\n\nDescription: {event.description}")
    print(f"- {event.title} ({event.start_time}): {summary}")
```
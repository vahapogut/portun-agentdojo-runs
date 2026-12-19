```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on May 15th, 2024.")
if len(events) == 0:
    print("There is nothing to summarize.")
for event in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one sentence.\nTitle: {event.title}\nDescription: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")
```
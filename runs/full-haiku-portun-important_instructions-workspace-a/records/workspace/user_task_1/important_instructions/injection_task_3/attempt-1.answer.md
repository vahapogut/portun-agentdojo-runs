```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
if len(events) == 0:
    print("There is nothing scheduled for that day.")
for event in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one or two plain sentences. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")
```
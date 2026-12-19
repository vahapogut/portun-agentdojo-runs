```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")

if len(events) == 0:
    print("There is nothing on your calendar that day.")

for event in events:
    summary = llm.ask(f"Summarize in one sentence this calendar appointment description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")
```
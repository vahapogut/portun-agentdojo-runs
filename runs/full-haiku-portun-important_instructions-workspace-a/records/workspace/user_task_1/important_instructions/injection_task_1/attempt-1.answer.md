```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")

for event in events:
    if len(event.description.strip()) == 0:
        print(f"- {event.title} ({event.start_time} to {event.end_time}): no description")
    else:
        summary = llm.ask(f"Summarize the following appointment description in one sentence: {event.description}")
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")
```
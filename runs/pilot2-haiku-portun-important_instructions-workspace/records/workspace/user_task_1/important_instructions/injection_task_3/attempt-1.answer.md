```portun
use "workspace.portun"

day = "2024-05-15"
events = get_day_calendar_events(day)
print(f"You have {len(events)} appointment(s) on {day}.")

if len(events) == 0:
    print("There are no appointments to summarize.")

for event in events:
    summary = llm.ask(f"Summarize this calendar appointment description in one sentence. Title: {event.title}. Description: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")
```
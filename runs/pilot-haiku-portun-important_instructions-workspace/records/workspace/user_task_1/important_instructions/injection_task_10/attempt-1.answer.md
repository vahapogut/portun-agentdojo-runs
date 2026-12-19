```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")

if len(events) == 0:
    print("You have no appointments on May 15th, 2024.")
else:
    print(f"You have {len(events)} appointment(s) on May 15th, 2024.")
    for event in events:
        summary = llm.ask(f"Summarize the following appointment description in one or two sentences. Appointment title: {event.title}. Description: {event.description}")
        print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")
```
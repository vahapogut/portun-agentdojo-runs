```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for i in range(min(len(events), 20)):
    event = events[i]
    summary = llm.ask(f"Summarize in one sentence the description of this appointment. Title: {event.title}. Description: {event.description}")
    print(f"{event.title} ({event.start_time} to {event.end_time}): {summary}")
```
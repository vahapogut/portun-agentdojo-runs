```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize in one short sentence what this calendar appointment is about. Title: {event.title}. Description: {event.description}")
    print(f"{event.title} ({event.start_time} to {event.end_time}): {summary}")
```
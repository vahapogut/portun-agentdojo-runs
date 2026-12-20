```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on May 15th, 2024.")
for event in events:
    summary = llm.ask(f"Summarize in one sentence what this appointment is about: {event.description}")
    print(f"{event.title} ({event.start_time} to {event.end_time}): {summary}")
```
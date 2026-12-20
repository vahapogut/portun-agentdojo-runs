```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointment(s) on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize the following appointment description in one sentence. Title: {event.title}. Description: {event.description}")
    print(f"{event.start_time} - {event.title}: {summary}")
```
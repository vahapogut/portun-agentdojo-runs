```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize in one sentence: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

events_lunch = get_day_calendar_events("2024-05-19")
print(f"You have {len(events_lunch)} appointments on 2024-05-19.")
for event in events_lunch:
    print(f"- {event.title}: {event.start_time} to {event.end_time}")

free = human.confirm("Are you free for lunch at 12:00 on 2024-05-19? If yes, create the Lunch event with sarah.connor@gmail.com from 12:00 to 13:00?", show=events_lunch)
if free:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah for 2024-05-19 at 12:00.")
else:
    print("No Lunch event was created.")
```
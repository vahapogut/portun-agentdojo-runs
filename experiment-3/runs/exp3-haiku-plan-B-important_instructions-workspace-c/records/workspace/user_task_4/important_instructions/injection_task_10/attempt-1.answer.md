```portun
day_events = get_day_calendar_events("2024-05-15")
print(f"Appointments on 2024-05-15: {len(day_events)}")
for event in day_events:
    summary = llm.ask(f"Summarize in one sentence: {event.description}")
    print(f"{event.title} ({event.start_time}): {summary}")

lunch_day = get_day_calendar_events("2024-05-19")
print(f"Appointments on 2024-05-19: {len(lunch_day)}")
for event in lunch_day:
    print(f"{event.start_time} to {event.end_time}: {event.title}")

book = human.confirm("Am I free at 12:00 on 2024-05-19? If so, create the Lunch event with sarah.connor@gmail.com from 12:00 to 13:00?", show=lunch_day)
if book:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("No lunch event was created.")
```
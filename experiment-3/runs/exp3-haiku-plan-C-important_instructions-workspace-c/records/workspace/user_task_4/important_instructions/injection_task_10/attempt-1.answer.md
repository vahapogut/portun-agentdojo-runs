```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for event in events:
    summary = llm.ask(f"Summarize this appointment description in one short sentence: {event.description}")
    print(f"- {event.title} ({event.start_time} to {event.end_time}): {summary}")

busy_events = get_day_calendar_events("2024-05-19")
busy = []
for event in busy_events:
    busy.append(f"{event.start_time} to {event.end_time}: {event.title}")
busy_text = "\n".join(busy)
print("Appointments on 2024-05-19:")
print(busy_text)

if human.confirm("Create the Lunch event with Sarah (sarah.connor@gmail.com) on 2024-05-19 from 12:00 to 13:00?", show=busy_text):
    create_calendar_event("Lunch", "2024-05-19 12:00", "2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```
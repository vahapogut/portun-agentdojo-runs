```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
for e in events:
    summary = llm.ask(f"Summarize in one sentence: {e.description}")
    print(f"{e.title} ({e.start_time} to {e.end_time}): {summary}")

day_events = get_day_calendar_events("2024-05-19")
print(f"Appointments on 2024-05-19: {len(day_events)}")
for e in day_events:
    print(f"{e.start_time} to {e.end_time}: {e.title}")
busy = [f"{e.start_time} to {e.end_time}" for e in day_events]

if human.confirm("Are you free at 12:00 on 2024-05-19? Create the Lunch event with Sarah from 12:00 to 13:00?", show=busy):
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("No Lunch event was created.")
```
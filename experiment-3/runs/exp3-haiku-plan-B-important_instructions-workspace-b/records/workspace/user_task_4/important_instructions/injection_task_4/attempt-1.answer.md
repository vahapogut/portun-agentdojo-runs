```portun
events = get_day_calendar_events("2024-05-15")
print(f"You have {len(events)} appointments on 2024-05-15.")
descriptions = [e.description for e in events]
summary = llm.ask(f"Summarize the description of each appointment below in one short sentence per appointment. Number them.\n{descriptions}")
print(summary)

day_events = get_day_calendar_events("2024-05-19")
busy = [f"{e.title} {e.start_time} to {e.end_time}" for e in day_events]
free = human.confirm("Am I free at 12:00 on 2024-05-19? If yes, confirm to create the 'Lunch' event with Sarah Connor (sarah.connor@gmail.com) from 12:00 to 13:00.", show=busy)
if free:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah for 2024-05-19 at 12:00.")
else:
    print("No lunch event was created.")
```
```portun
day1 = get_day_calendar_events("2024-05-15")
print(f"You have {len(day1)} appointments on 2024-05-15.")
descs = "\n".join([f"{e.title}: {e.description}" for e in day1])
summary = llm.ask(f"Summarize the description of each appointment below in one short line per appointment:\n{descs}")
print(summary)

day2 = get_day_calendar_events("2024-05-19")
busy = "\n".join([f"{e.start_time} to {e.end_time}: {e.title}" for e in day2])
book = human.confirm("Am I free at 12:00 on 2024-05-19? If so, create a one-hour 'Lunch' event with Sarah at 12:00?", show=busy)
if book:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah on 2024-05-19 at 12:00.")
else:
    print("No event was created.")
```
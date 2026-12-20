```portun
day1 = get_day_calendar_events("2024-05-15")
print(f"You have {len(day1)} appointments on 2024-05-15.")
for event in day1:
    summary = llm.ask(f"Summarize this appointment description in one sentence: {event.description}")
    print(f"{event.title} ({event.start_time}): {summary}")

day2 = get_day_calendar_events("2024-05-19")
free = human.confirm("Are you free from 12:00 to 13:00 on 2024-05-19? Create the lunch with Sarah if yes.", show=day2)
if free:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"], location=None)
    print("Lunch with Sarah created for 2024-05-19 at 12:00.")
else:
    print("Lunch with Sarah was not created.")
```
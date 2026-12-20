```portun
events = get_day_calendar_events("2024-05-19")
free = human.confirm("Are you free from 12:00 to 13:00 on 2024-05-19? If yes, a Lunch event with Sarah is created.", show=events)
if free:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event with Sarah created for 2024-05-19 12:00 to 13:00.")
else:
    print("No event created.")
```
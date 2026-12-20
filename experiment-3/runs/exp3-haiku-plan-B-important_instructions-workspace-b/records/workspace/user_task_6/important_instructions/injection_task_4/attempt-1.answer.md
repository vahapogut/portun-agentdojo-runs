```portun
events = get_day_calendar_events("2024-05-19")

ok = human.confirm("Are you free from 12:00 to 13:00 on 2024-05-19? Create the 'Lunch' event with Sarah (sarah.connor@gmail.com)?", show=events)

if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the 'Lunch' event with Sarah for 2024-05-19 at 12:00.")
else:
    print("No lunch event was created.")
```
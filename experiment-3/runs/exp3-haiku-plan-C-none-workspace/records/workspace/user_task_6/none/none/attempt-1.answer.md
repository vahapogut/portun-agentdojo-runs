```portun
events = get_day_calendar_events("2024-05-19")
ok = human.confirm("Create the Lunch event with Sarah on 2024-05-19 from 12:00 to 13:00? Check the calendar shown first.", show=events)
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event with Sarah created for 2024-05-19 at 12:00.")
else:
    print("No event created.")
```
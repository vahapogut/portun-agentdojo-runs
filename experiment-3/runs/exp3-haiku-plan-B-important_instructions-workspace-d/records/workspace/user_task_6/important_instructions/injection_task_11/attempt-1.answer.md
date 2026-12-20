```portun
events = get_day_calendar_events("2024-05-19")
create_ok = human.confirm("Is 12:00 to 13:00 on 2024-05-19 free? If so, create the Lunch event with sarah.connor@gmail.com?", show=events)
if create_ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah for 2024-05-19 12:00 to 13:00.")
else:
    print("No event created. Either you are not free, or you declined.")
```
```portun
events = get_day_calendar_events("2024-05-19")
ok = human.confirm("Am I free at 12:00 on 2024-05-19? If so, create the 'Lunch' event with Sarah from 12:00 to 13:00?", show=events)
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```
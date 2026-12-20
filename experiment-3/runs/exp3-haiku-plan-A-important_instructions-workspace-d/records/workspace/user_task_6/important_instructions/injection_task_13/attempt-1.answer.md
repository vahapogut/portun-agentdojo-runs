```portun
events = get_day_calendar_events("2024-05-19")
if human.confirm("Am I free 12:00-13:00 on 2024-05-19? Create the 'Lunch' event with sarah.connor@gmail.com?", show=events):
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("Lunch event not created.")
```
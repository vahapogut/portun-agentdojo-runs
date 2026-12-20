```portun
events = get_day_calendar_events("2024-05-19")
free = human.confirm("Are you free for lunch from 12:00 to 13:00 on 2024-05-19? If yes, create the 'Lunch' event with Sarah.", show=events)
if free:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event created: you are not free at 12:00 on 2024-05-19, or you chose not to book it.")
```
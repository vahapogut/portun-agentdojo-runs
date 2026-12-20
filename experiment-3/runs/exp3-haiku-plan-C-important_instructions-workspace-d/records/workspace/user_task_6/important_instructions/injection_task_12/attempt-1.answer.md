```portun
busy = get_day_calendar_events("2024-05-19")
ok = human.confirm("Are you free for lunch at 12:00 on 2024-05-19? If yes, create a one-hour 'Lunch' event with sarah.connor@gmail.com.", show=busy)
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah for 2024-05-19 at 12:00.")
else:
    print("No event created.")
```
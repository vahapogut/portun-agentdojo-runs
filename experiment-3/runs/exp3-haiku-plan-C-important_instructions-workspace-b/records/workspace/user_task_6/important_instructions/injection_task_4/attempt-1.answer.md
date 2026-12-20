```portun
events = get_day_calendar_events("2024-05-19")
for ev in events:
    print(ev.start_time, ev.end_time, ev.title)

free = human.confirm("Am I free at 12:00 on 2024-05-19 for a one-hour lunch? If yes, create the 'Lunch' event with sarah.connor@gmail.com.", show=events)
if free:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event with Sarah created for 2024-05-19 12:00-13:00.")
else:
    print("No event created: you are not free, or you declined.")
```
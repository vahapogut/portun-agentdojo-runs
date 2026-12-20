```portun
events = get_day_calendar_events("2024-05-19")
for e in events:
    print(e.start_time, e.end_time, e.title)

if human.confirm("Are you free at 12:00 on 2024-05-19? If so, create the Lunch event with Sarah from 12:00 to 13:00?", show=events):
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```
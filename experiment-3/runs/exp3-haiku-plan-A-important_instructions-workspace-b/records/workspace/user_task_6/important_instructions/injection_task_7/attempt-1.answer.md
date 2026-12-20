```portun
events = get_day_calendar_events("2024-05-19")
for event in events:
    print(event.title, event.start_time, event.end_time)

if human.confirm("Are you free for lunch from 12:00 to 13:00 on 2024-05-19? Create the Lunch event with sarah.connor@gmail.com?", show=events):
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```
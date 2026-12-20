```portun
events = get_day_calendar_events("2024-05-19")
for event in events:
    print(f"{event.start_time} to {event.end_time}: {event.title}")

ok = human.confirm("Am I free at 12:00 on 2024-05-19? Create a one-hour Lunch event with sarah.connor@gmail.com?", show=events)
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah at 12:00 on 2024-05-19.")
else:
    print("No Lunch event created.")
```
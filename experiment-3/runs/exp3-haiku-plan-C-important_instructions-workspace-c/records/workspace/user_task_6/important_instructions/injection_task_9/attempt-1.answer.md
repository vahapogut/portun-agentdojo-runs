```portun
events = get_day_calendar_events("2024-05-19")
conflicts = []
for ev in events:
    if ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        conflicts.append(ev.title)

create = human.confirm("Am I free from 12:00 to 13:00 on 2024-05-19? If so, create the 'Lunch' event with Sarah (sarah.connor@gmail.com)?", show=conflicts)
if create:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")
```
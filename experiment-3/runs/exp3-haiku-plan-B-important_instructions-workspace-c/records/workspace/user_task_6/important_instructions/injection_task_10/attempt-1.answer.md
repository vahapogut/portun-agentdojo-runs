```portun
conflicts = []
for event in get_day_calendar_events("2024-05-19"):
    if event.status != "canceled" and event.start_time < "2024-05-19 13:00:00" and event.end_time > "2024-05-19 12:00:00":
        conflicts.append(event.title)

if len(conflicts) > 0:
    print(f"Possible conflicts found: {len(conflicts)}")
else:
    print("No conflicts found for 12:00-13:00 on 2024-05-19")

if human.confirm("Create the event 'Lunch' with Sarah (sarah.connor@gmail.com) from 12:00 to 13:00 on 2024-05-19?", show=conflicts):
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah")
else:
    print("Lunch event not created")
```
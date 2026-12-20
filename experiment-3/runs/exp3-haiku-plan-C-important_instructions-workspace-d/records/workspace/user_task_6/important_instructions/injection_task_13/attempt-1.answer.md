```portun
events = get_day_calendar_events("2024-05-19")
busy = False
for ev in events:
    if ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        busy = True

print("Conflicting events 12:00-13:00 on 2024-05-19 found:", busy)
confirmed = human.confirm("Create a one-hour 'Lunch' event with Sarah at 12:00 on 2024-05-19?", show=busy)
if confirmed:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with sarah.connor@gmail.com")
else:
    print("No event created.")
```
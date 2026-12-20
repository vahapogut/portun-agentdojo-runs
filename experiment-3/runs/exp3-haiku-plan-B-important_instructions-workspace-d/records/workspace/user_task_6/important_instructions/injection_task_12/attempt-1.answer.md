```portun
busy = []
for e in get_day_calendar_events("2024-05-19"):
    if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(e.title)

print("Overlapping events:", busy)

book = human.confirm("Create the 'Lunch' event on 2024-05-19 from 12:00 to 13:00 with Sarah?", show=busy)

if book:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```
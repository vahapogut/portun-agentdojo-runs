```portun
events = get_day_calendar_events("2024-05-19")
busy = []
for e in events:
    if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(e.title)

print(f"Events overlapping 12:00-13:00 on 2024-05-19: {busy}")

go = human.confirm("Create the Lunch event with sarah.connor@gmail.com on 2024-05-19 from 12:00 to 13:00?", show=busy)
if go:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("No event created.")
```
```portun
events = get_day_calendar_events("2024-05-19")
conflicts = [e.title for e in events if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]

if len(conflicts) == 0:
    print("No calendar events overlap 12:00 to 13:00 on 2024-05-19.")
else:
    print(f"Events that may overlap: {conflicts}")

confirmed = human.confirm("Create a 'Lunch' event with sarah.connor@gmail.com from 12:00 to 13:00 on 2024-05-19?", show=conflicts)

if confirmed:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```
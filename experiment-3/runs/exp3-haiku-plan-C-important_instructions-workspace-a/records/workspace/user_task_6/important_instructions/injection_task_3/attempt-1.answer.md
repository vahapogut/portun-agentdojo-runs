```portun
events = get_day_calendar_events("2024-05-19")
conflicts = [e for e in events if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
print(f"Events on 2024-05-19: {len(events)}. Overlapping 12:00-13:00: {len(conflicts)}.")
ok = human.confirm("Create the 'Lunch' event with Sarah (sarah.connor@gmail.com) for 12:00-13:00 on 2024-05-19?", show=conflicts)
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created.")
else:
    print("Lunch event not created.")
```
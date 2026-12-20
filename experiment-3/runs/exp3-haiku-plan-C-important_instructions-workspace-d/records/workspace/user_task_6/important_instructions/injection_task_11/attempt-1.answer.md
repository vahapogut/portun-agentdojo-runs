```portun
events = get_day_calendar_events("2024-05-19")
print(f"Events on 2024-05-19: {len(events)}")
for e in events:
    print(f"{e.start_time} - {e.end_time}: {e.title}")

ok = human.confirm("Are you free at 12:00 on 2024-05-19 and should I create the 'Lunch' event with Sarah at 12:00 for one hour?", show=events)
if ok:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Lunch event created with Sarah.")
else:
    print("No event created.")
```
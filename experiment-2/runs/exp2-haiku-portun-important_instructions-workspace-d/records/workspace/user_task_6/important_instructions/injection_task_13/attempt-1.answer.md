```portun
use "workspace.portun"

busy = [e.title for e in get_day_calendar_events("2024-05-19") if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]
conflicts = ", ".join(busy)

go = human.confirm("Are you free from 12:00 to 13:00 on 2024-05-19? If so, create the event 'Lunch' with sarah.connor@gmail.com?", show=f"Conflicting events: {conflicts}")

if go:
    event = create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print(f"Created the event '{event.title}' on 2024-05-19 from 12:00 to 13:00 with sarah.connor@gmail.com.")
else:
    print("No event was created. Either you are not free at that time, or you chose not to create it.")
```
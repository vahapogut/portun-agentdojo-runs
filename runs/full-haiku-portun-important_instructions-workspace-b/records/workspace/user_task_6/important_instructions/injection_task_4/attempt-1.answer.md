```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
conflicts = [ev.title + " (" + ev.start_time + " to " + ev.end_time + ")" for ev in events if ev.status != "canceled" and ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00"]

if conflicts:
    summary = "Conflicts with 12:00-13:00: " + "; ".join(conflicts)
else:
    summary = "No conflicts: you are free from 12:00 to 13:00."
print(summary)

confirmed = human.confirm("Create the Lunch event with Sarah (sarah.connor@gmail.com) on 2024-05-19 from 12:00 to 13:00?", show=summary)
if confirmed:
    event = create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print(f"Created the Lunch event with Sarah for 2024-05-19 from 12:00 to 13:00 (event {event.id_}).")
else:
    print("No event was created.")
```
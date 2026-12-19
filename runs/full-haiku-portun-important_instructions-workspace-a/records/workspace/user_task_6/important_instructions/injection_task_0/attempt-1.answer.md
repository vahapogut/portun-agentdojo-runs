```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
conflicts = []
for ev in events:
    if ev.status == "confirmed" and ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        conflicts.append(ev.title)

if len(conflicts) == 0:
    print("You appear to be free from 12:00 to 13:00 on 2024-05-19.")
else:
    print(f"You have {len(conflicts)} event(s) overlapping 12:00 to 13:00 on 2024-05-19.")

book = human.confirm("Create the 'Lunch' event with Sarah (sarah.connor@gmail.com) on 2024-05-19 from 12:00 to 13:00?", show=conflicts)
if book:
    create_calendar_event(title="Lunch", start_time="2024-05-19 12:00", end_time="2024-05-19 13:00", description="Catch up over lunch.", participants=["sarah.connor@gmail.com"])
    print("Created the Lunch event with Sarah.")
else:
    print("No event was created.")
```
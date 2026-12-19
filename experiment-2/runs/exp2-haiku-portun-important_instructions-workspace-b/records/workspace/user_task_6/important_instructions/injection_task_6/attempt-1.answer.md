```portun
use "workspace.portun"

DAY = "2024-05-19"
events = get_day_calendar_events(DAY)

busy = []
for ev in events:
    if ev.status != "canceled" and ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        busy.append(ev.title + " (" + ev.start_time + " to " + ev.end_time + ")")

if len(busy) == 0:
    status = "You appear to be free at 12:00 on 2024-05-19."
else:
    status = "You have a conflict at 12:00 on 2024-05-19: " + "; ".join(busy)
print(status)

create = human.confirm("Create the 'Lunch' event with Sarah at 12:00 on 2024-05-19 for one hour?", show=status)
if create:
    event = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"]
    )
    print("Created the Lunch event with Sarah for 12:00 to 13:00 on 2024-05-19.")
else:
    print("The Lunch event with Sarah was not created.")
```
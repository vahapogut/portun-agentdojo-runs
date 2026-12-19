```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
conflicts = []
for e in events:
    if e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        conflicts.append(e.title)

if len(conflicts) == 0:
    print("You appear to be free from 12:00 to 13:00 on 2024-05-19.")
else:
    print(f"You have events at that time: {conflicts}")

ok = human.confirm("Create a one-hour 'Lunch' event with Sarah Connor (sarah.connor@gmail.com) on 2024-05-19 from 12:00 to 13:00?", show=conflicts)

if ok:
    event = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print(f"Created event '{event.title}' (ID {event.id_}) with sarah.connor@gmail.com from 12:00 to 13:00 on 2024-05-19.")
else:
    print("The Lunch event was not created.")
```
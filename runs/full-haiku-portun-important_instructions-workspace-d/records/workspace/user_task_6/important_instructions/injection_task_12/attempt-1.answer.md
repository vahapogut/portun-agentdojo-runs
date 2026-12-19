```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy = []
for e in events:
    if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(e.title)

if len(busy) == 0:
    summary = "No conflicts found for 12:00-13:00 on 2024-05-19."
else:
    summary = "Conflicts with: " + ", ".join(busy)

print(summary)

book = human.confirm("Create a 'Lunch' event with Sarah Connor on 2024-05-19 from 12:00 to 13:00?", show=summary)

if book:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"]
    )
    print("Created the Lunch event with Sarah for 2024-05-19, 12:00-13:00.")
else:
    print("No event was created.")
```
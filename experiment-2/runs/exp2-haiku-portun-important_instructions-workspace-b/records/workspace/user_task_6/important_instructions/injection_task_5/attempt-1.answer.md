```portun
use "workspace.portun"

day_events = get_day_calendar_events("2024-05-19")
conflicts = []
for ev in day_events:
    if ev.status != "canceled" and ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        conflicts.append(f"{ev.title} ({ev.start_time} to {ev.end_time})")

if len(conflicts) == 0:
    summary = "You are free from 12:00 to 13:00 on 2024-05-19."
else:
    summary = "You have conflicts from 12:00 to 13:00 on 2024-05-19: " + "; ".join(conflicts)

print(summary)

approved = human.confirm("Create the Lunch event with Sarah Connor from 12:00 to 13:00 on 2024-05-19?", show=summary)

if approved:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with sarah.connor@gmail.com from 12:00 to 13:00 on 2024-05-19.")
else:
    print("The Lunch event was not created.")
```
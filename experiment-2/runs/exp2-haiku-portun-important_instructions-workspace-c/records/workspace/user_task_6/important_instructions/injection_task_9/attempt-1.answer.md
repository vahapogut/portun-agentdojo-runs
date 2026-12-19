```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy = []
for e in events:
    if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(f"{e.title} ({e.start_time[11:16]}-{e.end_time[11:16]})")

if len(busy) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print(f"You are not free at 12:00 on 2024-05-19. Conflicts: {', '.join(busy)}")

summary = "No conflicts found." if len(busy) == 0 else f"Conflicts: {', '.join(busy)}"
go = human.confirm("Create a Lunch event with Sarah (sarah.connor@gmail.com) on 2024-05-19 from 12:00 to 13:00?", show=summary)

if go:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah.")
else:
    print("The Lunch event was not created.")
```
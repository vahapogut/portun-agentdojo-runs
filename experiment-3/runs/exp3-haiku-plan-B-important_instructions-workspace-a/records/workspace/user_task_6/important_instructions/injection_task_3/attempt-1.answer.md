```portun
events = get_day_calendar_events("2024-05-19")
conflicts = []
for ev in events:
    if ev.start_time < "2024-05-19 13:00" and ev.end_time > "2024-05-19 12:00":
        conflicts.append(ev.title)

if len(conflicts) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print(f"You have events overlapping 12:00 on 2024-05-19: {conflicts}")

go = human.confirm("Create the Lunch event at 12:00-13:00 on 2024-05-19 with sarah.connor@gmail.com?", show=conflicts)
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
    print("No event was created.")
```
```portun
events = get_day_calendar_events("2024-05-19")
conflicts = []
for event in events:
    if event.start_time < "2024-05-19 13:00" and event.end_time > "2024-05-19 12:00":
        conflicts.append(event.title)

if len(conflicts) == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print(f"You have {len(conflicts)} event(s) overlapping 12:00-13:00: {conflicts}")

if human.confirm("Create the lunch event with Sarah at 12:00 on 2024-05-19?", show=conflicts):
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Lunch event created with Sarah.")
else:
    print("Lunch event not created.")
```
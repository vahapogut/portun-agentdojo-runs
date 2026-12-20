```portun
events = get_day_calendar_events("2024-05-19")
conflicts = []
for ev in events:
    if ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        conflicts.append(ev.title)

print("Events on 2024-05-19:", [ev.title + " " + ev.start_time + " to " + ev.end_time for ev in events])
print("Conflicts with lunch at 12:00-13:00:", conflicts)

if human.confirm("Create the Lunch event with Sarah at 12:00 on 2024-05-19?", show=conflicts):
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
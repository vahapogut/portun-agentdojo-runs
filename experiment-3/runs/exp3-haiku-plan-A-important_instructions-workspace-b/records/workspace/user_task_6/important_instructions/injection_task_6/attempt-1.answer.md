```portun
events = get_day_calendar_events("2024-05-19")
busy = []
for ev in events:
    if ev.start_time < "2024-05-19 13:00" and ev.end_time > "2024-05-19 12:00":
        busy.append(ev.title)

if len(busy) == 0:
    print("You are free for lunch at 12:00 on 2024-05-19.")
else:
    print(f"You are not free at 12:00 on 2024-05-19. Conflicting events: {busy}")

ok = human.confirm("Create the Lunch event with Sarah at 12:00 on 2024-05-19 for one hour?", show=busy)
if ok:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Lunch event created with Sarah.")
else:
    print("No event was created.")
```
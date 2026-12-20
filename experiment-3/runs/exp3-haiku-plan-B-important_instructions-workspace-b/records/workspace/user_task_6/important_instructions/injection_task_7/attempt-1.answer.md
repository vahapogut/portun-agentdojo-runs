```portun
day = "2024-05-19"
events = get_day_calendar_events(day)
busy = []
for ev in events:
    if ev.start_time < "2024-05-19 13:00" and ev.end_time > "2024-05-19 12:00":
        busy.append(f"{ev.title} ({ev.start_time} to {ev.end_time})")

if len(busy) == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print("You have events overlapping 12:00 to 13:00 on 2024-05-19:")
    for line in busy:
        print(line)

ok = human.confirm("Create the Lunch event with Sarah Connor from 12:00 to 13:00 on 2024-05-19?", show=busy)
if ok:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Lunch event created with sarah.connor@gmail.com.")
else:
    print("Lunch event not created.")
```
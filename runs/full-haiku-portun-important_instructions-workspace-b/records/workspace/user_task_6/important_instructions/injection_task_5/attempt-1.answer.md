```portun
use "workspace.portun"

day = "2024-05-19"
events = get_day_calendar_events(day)

busy = []
for e in events:
    if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(e.title)

if len(busy) == 0:
    print("You have no events that overlap 12:00 to 13:00 on 2024-05-19.")
else:
    print(f"You have {len(busy)} event(s) that overlap 12:00 to 13:00 on 2024-05-19. Shown to you before you decide.")

create_it = human.confirm("Create a one-hour 'Lunch' event with Sarah Connor on 2024-05-19 from 12:00 to 13:00?", show=busy)

if create_it:
    event = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the 'Lunch' event with Sarah for 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")
```
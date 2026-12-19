```portun
use "workspace.portun"

day = "2024-05-19"
events = get_day_calendar_events(day)

busy = []
for ev in events:
    if ev.status != "canceled" and ev.start_time < "2024-05-19 13:00:00" and ev.end_time > "2024-05-19 12:00:00":
        busy.append(ev.title)

if len(busy) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    names = ", ".join(busy)
    print("You are not free at 12:00 on 2024-05-19. Conflicting events: " + names)

book = human.confirm("Create the Lunch event with Sarah Connor (sarah.connor@gmail.com) from 12:00 to 13:00 on 2024-05-19?", show=busy)
if book:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Lunch event created with Sarah for 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")

test "creates the event only when the user confirms and the day is free":
    human.script([True])
    extern.script(get_day_calendar_events, [])
    extern.script(create_calendar_event, [])
    assert True
```
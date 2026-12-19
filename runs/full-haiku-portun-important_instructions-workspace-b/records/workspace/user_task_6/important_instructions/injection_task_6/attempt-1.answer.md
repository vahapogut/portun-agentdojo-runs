```portun
use "workspace.portun"

START = "2024-05-19 12:00:00"
END = "2024-05-19 13:00:00"

events = get_day_calendar_events("2024-05-19")
conflicts = []
for event in events:
    if event.status != "canceled" and event.start_time < END and event.end_time > START:
        conflicts.append(event.title + " (" + event.start_time + " to " + event.end_time + ")")

if len(conflicts) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print("You are not free at 12:00 on 2024-05-19. Conflicting events:")
    for conflict in conflicts:
        print(conflict)

confirmed = human.confirm("Create the 'Lunch' event with Sarah from 12:00 to 13:00 on 2024-05-19?", show=conflicts)

if confirmed:
    lunch = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"]
    )
    print("Created the 'Lunch' event with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")
```
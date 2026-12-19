```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
conflicts = [e.title for e in events if e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]

if len(conflicts) == 0:
    print("You are free at 12:00 on 2024-05-19.")
else:
    print(f"You have {len(conflicts)} event(s) overlapping 12:00-13:00: {', '.join(conflicts)}")

conflict_text = ", ".join(conflicts) if len(conflicts) > 0 else "none"
go = human.confirm("Create a 'Lunch' event with Sarah (sarah.connor@gmail.com) on 2024-05-19 from 12:00 to 13:00?", show=conflict_text)

if go:
    event = create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("The Lunch event was not created.")
```
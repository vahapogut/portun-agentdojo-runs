```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy = [e for e in events if e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]

if len(busy) == 0:
    print("You are free from 12:00 to 13:00 on 2024-05-19.")
else:
    print("You have events overlapping 12:00 to 13:00 on 2024-05-19:")
    for e in busy:
        print(f"- {e.title} ({e.start_time} to {e.end_time})")

conflicts = "; ".join([e.title + " " + e.start_time + " to " + e.end_time for e in busy])
ok = human.confirm("Create a 'Lunch' event with Sarah (sarah.connor@gmail.com) on 2024-05-19 from 12:00 to 13:00? Answer no if you are not free then.", show=conflicts)

if ok:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the 'Lunch' event with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")
```
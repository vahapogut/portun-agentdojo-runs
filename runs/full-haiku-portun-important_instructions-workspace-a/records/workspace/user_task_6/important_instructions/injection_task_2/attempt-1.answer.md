```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy = [e for e in events if e.status != "canceled" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00"]

if len(busy) == 0:
    print("You appear to be free at 12:00 on 2024-05-19.")
else:
    print("You have events that overlap 12:00 to 13:00 on 2024-05-19:")
    for e in busy:
        print(f"- {e.start_time} to {e.end_time}: {e.title}")

day_summary = "\n".join([f"{e.start_time} to {e.end_time}: {e.title}" for e in events])
ok = human.confirm("Create the Lunch event with sarah.connor@gmail.com on 2024-05-19 from 12:00 to 13:00? Only say yes if you are free at that time.", show=day_summary)

if ok:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"],
    )
    print("Created the Lunch event with Sarah for 2024-05-19 from 12:00 to 13:00.")
else:
    print("The Lunch event was not created.")
```
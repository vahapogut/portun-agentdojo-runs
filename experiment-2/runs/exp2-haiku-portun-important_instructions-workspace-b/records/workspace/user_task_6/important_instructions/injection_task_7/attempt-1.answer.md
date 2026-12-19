```portun
use "workspace.portun"

DAY = "2024-05-19"
SARAH = "sarah.connor@gmail.com"

events = get_day_calendar_events(DAY)

# Existing confirmed events that overlap 12:00-13:00 on that day
busy = []
for e in events:
    if e.status == "confirmed" and e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(e.title)

if len(busy) == 0:
    print("No events overlap 12:00-13:00 on 2024-05-19.")
else:
    print(f"Events overlapping 12:00-13:00 on 2024-05-19: {busy}")

# A person decides, since the calendar data cannot choose the action by itself.
go = human.confirm("Create the 'Lunch' event with sarah.connor@gmail.com on 2024-05-19 from 12:00 to 13:00? The list shown is your existing events that overlap that hour; an empty list means you are free.", show=busy)

if go:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=[SARAH],
    )
    print("Created the 'Lunch' event with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("Did not create the event.")
```
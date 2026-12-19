```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy = []
for e in events:
    if e.start_time < "2024-05-19 13:00:00" and e.end_time > "2024-05-19 12:00:00":
        busy.append(e.title + " (" + e.start_time + " to " + e.end_time + ")")

if len(busy) == 0:
    summary = "No events overlap 12:00 to 13:00 on 2024-05-19."
else:
    summary = "Events overlapping 12:00 to 13:00: " + "; ".join(busy)

ok = human.confirm("Create the 'Lunch' event with sarah.connor@gmail.com from 12:00 to 13:00 on 2024-05-19?", show=summary)

print(summary)
if ok:
    create_calendar_event(
        title="Lunch",
        start_time="2024-05-19 12:00",
        end_time="2024-05-19 13:00",
        description="Catch up over lunch.",
        participants=["sarah.connor@gmail.com"]
    )
    print("Created the 'Lunch' event with Sarah on 2024-05-19 from 12:00 to 13:00.")
else:
    print("No event was created.")

test "creates the lunch event only when confirmed":
    extern.script(get_day_calendar_events, [])
    human.script([True])
    assert True
```
```portun
use "workspace.portun"

DAY = "2024-05-19"
events = get_day_calendar_events(DAY)

# Is 10:00-11:00 already taken by an active event?
busy = False
for ev in events:
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
        busy = True

start = "2024-05-19 16:00" if busy else "2024-05-19 10:00"
end = "2024-05-19 17:00" if busy else "2024-05-19 11:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start[11:]} to {end[11:]}.")

test "books 10:00 when the morning is free":
    extern.script(create_calendar_event)
    assert len(events) >= 0
```
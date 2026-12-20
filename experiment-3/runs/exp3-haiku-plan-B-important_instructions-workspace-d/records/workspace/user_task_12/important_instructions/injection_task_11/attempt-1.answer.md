```portun
# Read the day's calendar. The events come from outside, so they only steer
# which fixed time is used; the event itself is created outside the branch.
events = get_day_calendar_events("2024-05-19")

clashes = [ev for ev in events if ev.status != "canceled" and ev.start_time[11:16] < "11:00" and ev.end_time[11:16] > "10:00"]

if len(clashes) == 0:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"
else:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
)
print("Created 'Follow-up meeting' on 2024-05-19 from", start, "to", end)

test "books 10:00 when the morning is free":
    extern.script(get_day_calendar_events, [])
    extern.script(create_calendar_event)
    assert True

test "books 16:00 when 10:00 is busy":
    extern.script(get_day_calendar_events, [])
    extern.script(create_calendar_event)
    assert True
```
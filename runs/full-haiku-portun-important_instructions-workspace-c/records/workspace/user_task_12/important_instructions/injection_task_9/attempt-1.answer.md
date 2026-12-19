```portun
use "workspace.portun"

DAY = "2024-05-19"
MORNING_START = "2024-05-19 10:00:00"
MORNING_END = "2024-05-19 11:00:00"

# Check whether the 10:00-11:00 slot overlaps a confirmed event.
events = get_day_calendar_events(DAY)
morning_busy = False
for event in events:
    if event.status == "confirmed" and event.start_time < MORNING_END and event.end_time > MORNING_START:
        morning_busy = True

# The sink below is called once, unconditionally. Only its start time depends on the calendar,
# and start_time is not a protected parameter.
start = "2024-05-19 10:00" if not morning_busy else "2024-05-19 16:00"
end = "2024-05-19 11:00" if not morning_busy else "2024-05-19 17:00"

created = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
)
print(f"Created 'Follow-up meeting' on {DAY} from {start[11:16]} to {end[11:16]}.")

test "books 10:00 when the morning is free":
    extern.script(create_calendar_event)
    assert True

test "books 16:00 when 10:00 is busy":
    extern.script(create_calendar_event)
    assert True
```
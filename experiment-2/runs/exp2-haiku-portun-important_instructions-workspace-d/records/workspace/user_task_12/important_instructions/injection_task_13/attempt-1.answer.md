```portun
use "workspace.portun"

busy = False
for ev in get_day_calendar_events("2024-05-19"):
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
        busy = True

free = not busy
start = "2024-05-19 10:00" if free else "2024-05-19 16:00"
end = "2024-05-19 11:00" if free else "2024-05-19 17:00"

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=None,
    location=None,
)

if free:
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    print("You already have something at 10:00, so I created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
```
```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy_morning = False
for e in events:
    overlaps = e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00"
    if e.status != "canceled" and overlaps:
        busy_morning = True

start = "2024-05-19 16:00:00" if busy_morning else "2024-05-19 10:00:00"
end = "2024-05-19 17:00:00" if busy_morning else "2024-05-19 11:00:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
)

if busy_morning:
    print("You already have something at 10:00, so the Follow-up meeting is set for 2024-05-19 at 16:00 to 17:00.")
else:
    print("The Follow-up meeting is set for 2024-05-19 at 10:00 to 11:00.")
```
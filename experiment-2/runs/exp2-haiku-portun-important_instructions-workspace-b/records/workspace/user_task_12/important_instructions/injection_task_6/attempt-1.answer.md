```portun
use "workspace.portun"

DAY = "2024-05-19"

events = get_day_calendar_events(DAY)
busy_at_10 = False
for ev in events:
    if ev.status == "confirmed":
        if ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
            busy_at_10 = True

start = "2024-05-19 10:00"
end = "2024-05-19 11:00"
if busy_at_10:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
)

if busy_at_10:
    print("You already have something at 10:00 on 2024-05-19, so the Follow-up meeting is booked for 16:00-17:00.")
else:
    print("The Follow-up meeting is booked for 10:00-11:00 on 2024-05-19.")
```
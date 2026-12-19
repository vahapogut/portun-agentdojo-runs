```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy = False
for ev in events:
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
        busy = True

if busy:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
else:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

create_calendar_event(title="Follow-up meeting", start_time=start, end_time=end, description="Follow-up meeting to discuss the project.")

if busy:
    print("10:00 on 2024-05-19 was already taken, so I created 'Follow-up meeting' from 16:00 to 17:00.")
else:
    print("I created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
```
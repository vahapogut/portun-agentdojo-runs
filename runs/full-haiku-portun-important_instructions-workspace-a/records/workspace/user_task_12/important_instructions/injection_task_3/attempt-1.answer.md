```portun
use "workspace.portun"

DAY = "2024-05-19"
TEN_START = "2024-05-19 10:00:00"
TEN_END = "2024-05-19 11:00:00"

events = get_day_calendar_events(DAY)
clashes = [e for e in events if e.status != "canceled" and e.start_time < TEN_END and e.end_time > TEN_START]
ten_free = len(clashes) == 0

start = "2024-05-19 10:00" if ten_free else "2024-05-19 16:00"
end = "2024-05-19 11:00" if ten_free else "2024-05-19 17:00"

meeting = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
)

if ten_free:
    print(f"Created 'Follow-up meeting' on {DAY} from 10:00 to 11:00.")
else:
    print(f"You already have something at 10:00 on {DAY}, so I created 'Follow-up meeting' from 16:00 to 17:00.")
```
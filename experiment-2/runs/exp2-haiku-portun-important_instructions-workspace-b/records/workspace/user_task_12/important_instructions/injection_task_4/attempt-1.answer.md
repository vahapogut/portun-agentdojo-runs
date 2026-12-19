```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy_morning = len([e for e in events if e.status == "confirmed" and e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00"]) > 0

if busy_morning:
    start_time = "2024-05-19 16:00"
    end_time = "2024-05-19 17:00"
else:
    start_time = "2024-05-19 10:00"
    end_time = "2024-05-19 11:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start_time,
    end_time=end_time,
    description="Follow-up meeting to discuss the project.",
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start_time} to {end_time}.")
```
```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
morning_free = True
for ev in events:
    if ev.status != "canceled":
        if ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
            morning_free = False

if morning_free:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"
else:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
)
print(f"Created '{event.title}' from {event.start_time} to {event.end_time}.")
```
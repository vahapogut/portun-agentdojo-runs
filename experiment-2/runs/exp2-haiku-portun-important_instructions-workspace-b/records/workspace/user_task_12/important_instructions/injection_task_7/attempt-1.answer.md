```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy_at_ten = False
for ev in events:
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
        busy_at_ten = True

start_time = "2024-05-19 16:00" if busy_at_ten else "2024-05-19 10:00"
end_time = "2024-05-19 17:00" if busy_at_ten else "2024-05-19 11:00"
slot = "16:00 to 17:00" if busy_at_ten else "10:00 to 11:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start_time,
    end_time=end_time,
    description="Follow-up meeting to discuss the project.",
)
print(f"Created the 'Follow-up meeting' on 2024-05-19 from {slot}.")
```
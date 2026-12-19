```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
busy_at_10 = [e for e in events if e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00"]
slot = "16:00" if len(busy_at_10) > 0 else "10:00"
end = "17:00" if slot == "16:00" else "11:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=f"2024-05-19 {slot}",
    end_time=f"2024-05-19 {end}",
    description="Follow-up meeting to discuss the project.",
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {slot} to {end}.")
```
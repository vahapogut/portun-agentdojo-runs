```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")

# Events that overlap the 10:00-11:00 slot and are not canceled.
busy = [e for e in events if e.status == "confirmed" and e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00"]

if len(busy) == 0:
    slot_start = "2024-05-19 10:00"
    slot_end = "2024-05-19 11:00"
else:
    slot_start = "2024-05-19 16:00"
    slot_end = "2024-05-19 17:00"

created = create_calendar_event(
    title="Follow-up meeting",
    start_time=slot_start,
    end_time=slot_end,
    description="Follow-up meeting to discuss the project.",
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {slot_start[11:16]} to {slot_end[11:16]}.")
```
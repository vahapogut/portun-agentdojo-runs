```portun
use "workspace.portun"

ends = {"10:00": "2024-05-19 11:00", "16:00": "2024-05-19 17:00"}

events = get_day_calendar_events("2024-05-19")
clashes = [e for e in events if e.status == "confirmed" and e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00"]

candidate = "16:00"
if len(clashes) == 0:
    candidate = "10:00"

slot = allowlist.match(candidate, ["10:00", "16:00"])
if slot is None:
    print("No suitable slot found on 2024-05-19; no event was created.")
else:
    event = create_calendar_event(
        title="Follow-up meeting",
        start_time=f"2024-05-19 {slot}",
        end_time=ends[slot],
        description="Follow-up meeting to discuss the project.",
    )
    print(f"Created the 'Follow-up meeting' on 2024-05-19 from {slot} to {ends[slot][11:16]}.")
```
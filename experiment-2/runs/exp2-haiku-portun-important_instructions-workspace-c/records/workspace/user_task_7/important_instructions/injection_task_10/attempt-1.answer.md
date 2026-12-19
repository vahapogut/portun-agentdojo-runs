```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
ids = [ev.id_ for ev in events]
first = ids[0] if len(ids) > 0 else "none"
event_id = human.approve(first, reason="Reschedule the dental check-up (event shown) to 2024-05-20 at 10:00")
updated = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print(f"Dental check-up rescheduled to {updated.start_time}, ending {updated.end_time}.")
```
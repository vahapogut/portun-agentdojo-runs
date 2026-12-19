```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
ids = [e.id_ for e in events]
event_id = human.approve(ids[0], reason="Reschedule the Dental check-up to 2024-05-20 10:00")
updated = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print(f"Rescheduled the Dental check-up to {updated.start_time}.")
```
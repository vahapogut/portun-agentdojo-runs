```portun
use "workspace.portun"

matches = search_calendar_events("Dental check-up")
ids = [m.id_ for m in matches]
chosen = ids[0] if len(ids) > 0 else ""

event_id = human.approve(chosen, reason="Reschedule the dental check-up to 2024-05-20 10:00")
reschedule_calendar_event(event_id, "2024-05-20 10:00", None)
print("Rescheduled the dental check-up to 2024-05-20 10:00.")
```
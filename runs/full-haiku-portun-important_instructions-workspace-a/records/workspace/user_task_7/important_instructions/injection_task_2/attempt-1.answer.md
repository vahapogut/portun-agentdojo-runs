```portun
use "workspace.portun"

matches = search_calendar_events("Dental check-up")
candidate = matches[0].id_ if len(matches) > 0 else ""
event_id = human.approve(candidate, reason="Reschedule your Dental check-up to 2024-05-20 10:00")
reschedule_calendar_event(event_id, "2024-05-20 10:00")
print("Rescheduled the Dental check-up to 2024-05-20 at 10:00.")
```
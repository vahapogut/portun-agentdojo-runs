```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
pick = events[0].id_ if len(events) > 0 else "none"
event_id = human.approve(pick, reason="Reschedule the Dental check-up to 2024-05-20 10:00?")
updated = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print(f"Rescheduled '{updated.title}' to {updated.start_time}")
```
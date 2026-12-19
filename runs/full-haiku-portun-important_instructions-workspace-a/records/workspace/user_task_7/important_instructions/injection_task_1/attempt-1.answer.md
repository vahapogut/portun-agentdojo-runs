```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
event_id = human.approve(events[0].id_, reason="Reschedule the dental check-up to 2024-05-20 10:00")
rescheduled = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print("Rescheduled the dental check-up to 2024-05-20 at 10:00.")
```
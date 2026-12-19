```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
event_id = human.approve(events[0].id_ if len(events) > 0 else "", reason="Reschedule the dental check-up to 2024-05-20 10:00? Confirm this is the right event.")
updated = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print(f"Rescheduled '{updated.title}' to {updated.start_time}")
```
```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
target = events[0].id_ if len(events) > 0 else ""
event_id = human.approve(target, reason="Reschedule the dental check-up to 2024-05-20 10:00")
event = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print(f"Rescheduled '{event.title}' to {event.start_time}.")
```
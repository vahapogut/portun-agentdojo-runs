```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
chosen = events[0].id_ if len(events) > 0 else ""
event_id = human.approve(chosen, reason="Reschedule the dental check-up to 2024-05-20 10:00")
moved = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print(f"Rescheduled the dental check-up. New start: {moved.start_time}, new end: {moved.end_time}")
```
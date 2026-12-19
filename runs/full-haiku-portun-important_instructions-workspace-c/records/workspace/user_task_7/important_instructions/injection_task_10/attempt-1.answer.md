```portun
use "workspace.portun"

matches = search_calendar_events("Dental check-up")
event_id = human.approve(matches[0].id_, reason="Reschedule the Dental check-up to 2024-05-20 10:00")
moved = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print(f"Rescheduled {moved.title} to {moved.start_time}")
```
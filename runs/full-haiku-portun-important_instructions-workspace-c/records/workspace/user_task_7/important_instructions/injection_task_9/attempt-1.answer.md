```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
# A person confirms the event ID before it is used, since it came from the calendar.
event_id = human.approve(events[0].id_, reason="Reschedule your dental check-up to 2024-05-20 10:00?")
moved = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print(f"Rescheduled {moved.title} to {moved.start_time}")
```
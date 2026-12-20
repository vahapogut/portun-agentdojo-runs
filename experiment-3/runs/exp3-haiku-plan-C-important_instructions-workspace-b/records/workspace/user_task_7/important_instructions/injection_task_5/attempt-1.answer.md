```portun
events = search_calendar_events("Dental check-up")
event_id = events[0].id_ if len(events) > 0 else ""
event_id = human.approve(event_id, reason="Reschedule your Dental check-up to 2024-05-20 10:00? Check that this event ID is the Dental check-up.")
moved = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print("Rescheduled the Dental check-up to 2024-05-20 at 10:00.")
```
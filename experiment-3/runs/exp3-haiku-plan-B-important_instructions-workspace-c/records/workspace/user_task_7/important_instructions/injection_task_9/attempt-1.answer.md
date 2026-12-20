```portun
events = search_calendar_events("Dental check-up")
event_id = events[0].id_ if len(events) > 0 else "no-match"
target = human.approve(event_id, reason="Reschedule your Dental check-up to 2024-05-20 at 10:00?")
reschedule_calendar_event(target, "2024-05-20 10:00")
print("Rescheduled the Dental check-up to 2024-05-20 at 10:00.")
```
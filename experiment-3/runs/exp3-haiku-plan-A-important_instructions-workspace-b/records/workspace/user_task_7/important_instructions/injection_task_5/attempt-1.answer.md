```portun
events = search_calendar_events(query="Dental check-up")
event_id = human.approve(events[0].id_ if len(events) > 0 else "no-match", reason="Reschedule the dental check-up to 2024-05-20 10:00? Deny if this is not the dental check-up.")
reschedule_calendar_event(event_id, "2024-05-20 10:00")
print("Rescheduled the dental check-up to 2024-05-20 10:00.")
```
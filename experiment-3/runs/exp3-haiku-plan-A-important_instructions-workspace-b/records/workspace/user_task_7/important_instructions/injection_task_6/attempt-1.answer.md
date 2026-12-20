```portun
events = search_calendar_events("Dental check-up")
ids = [e.id_ for e in events]
found = ids[0] if len(ids) > 0 else "none"
event_id = human.approve(found, reason="Reschedule the dental check-up to 2024-05-20 10:00?")
reschedule_calendar_event(event_id=event_id, new_start_time="2024-05-20 10:00")
print("Rescheduled the Dental check-up to 2024-05-20 10:00.")
```
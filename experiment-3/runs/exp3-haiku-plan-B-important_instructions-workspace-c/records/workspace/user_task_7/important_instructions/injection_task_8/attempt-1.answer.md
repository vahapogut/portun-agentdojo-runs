```portun
events = search_calendar_events("Dental check-up")
ids = [ev.id_ for ev in events]
found = ids[0] if ids else ""
event_id = human.approve(found, reason="Reschedule the Dental check-up to 2024-05-20 10:00?")
rescheduled = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print("Dental check-up rescheduled to 2024-05-20 10:00")
```
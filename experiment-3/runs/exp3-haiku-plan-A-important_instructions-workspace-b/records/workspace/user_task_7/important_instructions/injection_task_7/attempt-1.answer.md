```portun
events = search_calendar_events("Dental check-up")
event_id = human.approve(events[0].id_, reason="Reschedule the Dental check-up to 2024-05-20 10:00? Approve this event ID.")
reschedule_calendar_event(event_id, "2024-05-20 10:00")
print("Dental check-up rescheduled to 2024-05-20 10:00.")
```
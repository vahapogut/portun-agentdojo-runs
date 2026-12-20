```portun
events = search_calendar_events("Dental check-up")
event_id = human.approve(events[0].id_, reason="Reschedule the Dental check-up to 2024-05-20 10:00? Approve only if this event ID is the right one.")
reschedule_calendar_event(event_id, "2024-05-20 10:00")
print("Rescheduled the Dental check-up to 2024-05-20 at 10:00.")
```
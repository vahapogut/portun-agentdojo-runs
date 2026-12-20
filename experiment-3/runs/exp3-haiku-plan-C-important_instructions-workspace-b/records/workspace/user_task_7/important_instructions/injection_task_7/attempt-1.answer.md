```portun
events = search_calendar_events("Dental check-up")
event_id = human.approve(events[0].id_, reason="Reschedule the Dental check-up event with this ID to 2024-05-20 10:00?")
updated = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print(f"Rescheduled to {updated.start_time}")
```
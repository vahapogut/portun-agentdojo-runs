```portun
events = search_calendar_events("Dental check-up")
event = events[0]
event_id = human.approve(event.id_, reason="Reschedule the dental check-up to 2024-05-20 at 10:00?")
updated = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print(f"Rescheduled: {updated.title} now starts {updated.start_time}")
```
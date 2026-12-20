```portun
events = search_calendar_events(query="Dental check-up")
chosen = human.approve(events, reason="Reschedule these dental check-up events to 2024-05-20 10:00?")
for event in chosen:
    updated = reschedule_calendar_event(event_id=event.id_, new_start_time="2024-05-20 10:00")
    print("Rescheduled the dental check-up to 2024-05-20 10:00")
```
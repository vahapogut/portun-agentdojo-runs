```portun
events = search_calendar_events("Dental check-up")
if human.confirm("Reschedule the first event matching 'Dental check-up' to 2024-05-20 10:00?", show=events[0].title):
    event_id = human.approve(events[0].id_, reason="Event ID to reschedule to 2024-05-20 10:00")
    reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print("Dental check-up rescheduled to 2024-05-20 10:00.")
else:
    print("Dental check-up was not rescheduled.")
```
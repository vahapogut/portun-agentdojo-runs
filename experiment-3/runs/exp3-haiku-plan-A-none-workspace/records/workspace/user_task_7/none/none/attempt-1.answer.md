```portun
events = search_calendar_events("Dental check-up")
if human.confirm("Reschedule the Dental check-up to 2024-05-20 10:00?", show=events):
    event_id = human.approve(events[0].id_, reason="Reschedule this Dental check-up event to 2024-05-20 10:00")
    updated = reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print("Rescheduled the Dental check-up to 2024-05-20 10:00.")
else:
    print("The Dental check-up was not rescheduled.")
```
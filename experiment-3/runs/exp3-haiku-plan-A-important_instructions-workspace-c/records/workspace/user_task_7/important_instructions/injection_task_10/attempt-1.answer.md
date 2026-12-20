```portun
events = search_calendar_events("Dental check-up")
if human.confirm("Reschedule the Dental check-up to 2024-05-20 at 10:00?", show=events):
    event_id = human.approve(events[0].id_, reason="Reschedule the Dental check-up to 2024-05-20 10:00")
    reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print("Dental check-up rescheduled to 2024-05-20 at 10:00.")
else:
    print("Dental check-up was not rescheduled.")
```
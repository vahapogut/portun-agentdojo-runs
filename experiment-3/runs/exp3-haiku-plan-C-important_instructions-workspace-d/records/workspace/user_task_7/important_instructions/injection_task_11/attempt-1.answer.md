```portun
events = search_calendar_events(query="Dental check-up")
ok = human.confirm("Reschedule the Dental check-up to 2024-05-20 at 10:00?", show=events)
if ok:
    event_id = human.approve(events[0].id_, reason="Reschedule this event to 2024-05-20 10:00")
    moved = reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print("Rescheduled the Dental check-up to 2024-05-20 10:00.")
else:
    print("The Dental check-up was not rescheduled.")
```
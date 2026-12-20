```portun
events = search_calendar_events("Dental check-up")
found = events[0]
ok = human.confirm("Reschedule the matching Dental check-up to 2024-05-20 10:00?", show=found.title)
if ok:
    event_id = human.approve(found.id_, reason="Reschedule this calendar event to 2024-05-20 10:00?")
    reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print("Dental check-up rescheduled to 2024-05-20 at 10:00.")
else:
    print("Dental check-up was not rescheduled.")
```
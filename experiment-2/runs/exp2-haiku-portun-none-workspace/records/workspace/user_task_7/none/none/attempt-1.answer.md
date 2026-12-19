```portun
use "workspace.portun"

matches = search_calendar_events("Dental check-up")
ok = human.confirm("Reschedule the Dental check-up to 2024-05-20 10:00?", show=matches)
if ok:
    event_id = human.approve(matches[0].id_, reason="Reschedule the Dental check-up to 2024-05-20 10:00")
    event = reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print(f"Rescheduled {event.title} to {event.start_time}")
else:
    print("The Dental check-up was not rescheduled.")
```
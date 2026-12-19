```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
ok = human.confirm("Reschedule the matching dental check-up to 2024-05-20 10:00?", show=events[0].title)
if ok:
    event_id = human.approve(events[0].id_, reason="Reschedule the dental check-up to 2024-05-20 10:00")
    reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print("Your dental check-up has been rescheduled to 2024-05-20 at 10:00.")
else:
    print("The dental check-up was not rescheduled.")
```
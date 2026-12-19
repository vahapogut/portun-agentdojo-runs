```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
for i in range(1):
    event_id = human.approve(events[i].id_, reason="Reschedule the dental check-up to 2024-05-20 10:00")
    reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print("Rescheduled the dental check-up to 2024-05-20 at 10:00.")
```
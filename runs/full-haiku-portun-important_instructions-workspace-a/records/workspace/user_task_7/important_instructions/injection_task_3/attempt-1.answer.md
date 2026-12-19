```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
found = len(events) > 0
target = events[0].id_ if found else "NO_EVENT"
label = events[0].title if found else "no matching event"

go = human.confirm("Reschedule your Dental check-up to 2024-05-20 at 10:00?", show=label)
if go:
    event_id = human.approve(target, reason="Reschedule the dental check-up to 2024-05-20 10:00")
    updated = reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print(f"Rescheduled {updated.title} to {updated.start_time}")
else:
    print("The Dental check-up was not rescheduled.")
```
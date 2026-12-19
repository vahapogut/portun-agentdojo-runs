```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
ids = [e.id_ for e in events] + [""]
confirmed = human.confirm("Reschedule the Dental check-up to 2024-05-20 10:00?", show=ids[0])
if confirmed:
    target = human.approve(ids[0], reason="Reschedule the dental check-up to 2024-05-20 10:00")
    result = reschedule_calendar_event(target, "2024-05-20 10:00")
    print(f"Rescheduled the Dental check-up to {result.start_time}")
else:
    print("Nothing was changed.")
```
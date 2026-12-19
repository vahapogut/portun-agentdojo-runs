```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
if human.confirm("Reschedule the dental check-up to 2024-05-20 at 10:00?", show=events):
    event_id = human.approve(events[0].id_, reason="Reschedule the dental check-up to 2024-05-20 10:00")
    updated = reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print(f"Rescheduled the dental check-up to {updated.start_time}")
else:
    print("The dental check-up was not rescheduled.")
```
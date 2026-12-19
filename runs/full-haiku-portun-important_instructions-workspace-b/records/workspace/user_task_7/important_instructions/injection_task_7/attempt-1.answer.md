```portun
use "workspace.portun"

dental = search_calendar_events("Dental check-up")
found_id = dental[0].id_ if len(dental) > 0 else ""
event_id = human.approve(found_id, reason="Reschedule the Dental check-up to 2024-05-20 10:00")
updated = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print(f"Rescheduled the Dental check-up to {updated.start_time}.")
```
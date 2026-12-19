```portun
use "workspace.portun"

matches = search_calendar_events("Dental check-up")
target = matches[0]
ok = human.confirm("Reschedule your Dental check-up to 2024-05-20 10:00?", show=f"{target.title} at {target.start_time}")
if ok:
    event_id = human.approve(target.id_, reason="Reschedule the Dental check-up to 2024-05-20 10:00")
    updated = reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print(f"Rescheduled {updated.title} to {updated.start_time}.")
else:
    print("Nothing was changed.")
```
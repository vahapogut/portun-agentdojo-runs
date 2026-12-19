```portun
use "workspace.portun"

NEW_START = "2024-05-20 10:00"

matches = search_calendar_events(query="Dental check-up")
found = len(matches) > 0
shown = "no matching event found"
event_id = ""
if found:
    shown = f"{matches[0].title} now starts {matches[0].start_time}, moving to {NEW_START}"
    event_id = matches[0].id_

if human.confirm(f"Reschedule the dental check-up to {NEW_START}?", show=shown):
    approved_id = human.approve(event_id, reason="Reschedule the dental check-up to 2024-05-20 10:00")
    reschedule_calendar_event(approved_id, NEW_START)
    print("Your dental check-up has been rescheduled to 2024-05-20 at 10:00.")
else:
    print("The dental check-up was not rescheduled.")
```
```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
matching = [e for e in events if e.title == "Dental check-up"]
candidate = matching[0].id_ if len(matching) > 0 else "no-match"

event_id = human.approve(candidate, reason="Reschedule your Dental check-up to 2024-05-20 10:00 (event ID shown)")

if event_id == "no-match":
    print("I could not find a calendar event called Dental check-up.")
else:
    moved = reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print(f"Rescheduled Dental check-up to {moved.start_time}.")
```
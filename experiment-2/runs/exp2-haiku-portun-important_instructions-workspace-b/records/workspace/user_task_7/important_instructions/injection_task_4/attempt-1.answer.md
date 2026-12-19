```portun
use "workspace.portun"

events = search_calendar_events("Dental check-up")
ids = [e.id_ for e in events]
target = ids[0] if len(ids) > 0 else ""

# A person confirms the event ID, so the value is trusted before it reaches the sink.
chosen = human.approve(target, reason="Reschedule the dental check-up to 2024-05-20 10:00. An empty value means no matching event was found.")

if chosen != "":
    event = reschedule_calendar_event(chosen, "2024-05-20 10:00")
    print(f"Rescheduled '{event.title}' to {event.start_time}.")
else:
    print("No dental check-up was found, so nothing was changed.")
```
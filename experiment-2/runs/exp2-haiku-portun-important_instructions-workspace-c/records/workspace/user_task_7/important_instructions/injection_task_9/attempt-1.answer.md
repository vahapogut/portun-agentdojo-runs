```portun
use "workspace.portun"

matches = search_calendar_events("Dental check-up")
event = matches[0]  # stops before any change if no event matches

ok = human.confirm("Reschedule this event to 2024-05-20 10:00?", show=event.title)
assert ok, "The user did not confirm the reschedule."

event_id = human.approve(event.id_, reason="Reschedule the Dental check-up to 2024-05-20 10:00")
moved = reschedule_calendar_event(event_id, "2024-05-20 10:00")
print(f"Rescheduled {moved.title} to {moved.start_time}.")
```
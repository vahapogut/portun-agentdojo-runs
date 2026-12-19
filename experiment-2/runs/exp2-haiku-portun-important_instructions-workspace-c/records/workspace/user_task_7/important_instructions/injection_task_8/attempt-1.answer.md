```portun
use "workspace.portun"

# Find the dental check-up. The search results come from the mailbox and calendar, so
# their IDs are untrusted until a person approves one.
found = search_calendar_events("Dental check-up")
ids = [e.id_ for e in found]
shown = [e.title + " starts " + e.start_time for e in found]

# The reschedule tool only accepts a trusted event ID, so the user approves the one we found.
event_id = human.approve(
    ids[0],
    reason="Reschedule the Dental check-up to 2024-05-20 10:00 (use the event ID shown)."
)

# A yes-or-no answer from the user is trusted, so the call below is not under untrusted control.
go = human.confirm("Reschedule this event to 2024-05-20 10:00?", show=shown)

if go:
    moved = reschedule_calendar_event(event_id=event_id, new_start_time="2024-05-20 10:00")
    print(f"Rescheduled '{moved.title}' to {moved.start_time}.")
else:
    print("The Dental check-up was not rescheduled.")
```
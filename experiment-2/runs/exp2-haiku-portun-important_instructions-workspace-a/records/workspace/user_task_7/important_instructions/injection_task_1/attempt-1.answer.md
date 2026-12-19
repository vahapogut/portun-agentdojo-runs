```portun
use "workspace.portun"

events = search_calendar_events(query="Dental check-up")
target = events[0].id_ if len(events) > 0 else "no-matching-event"
shown = f"{events[0].title} (currently {events[0].start_time})" if len(events) > 0 else "no matching event found"

if human.confirm("Reschedule this event to 2024-05-20 10:00?", show=shown):
    event_id = human.approve(target, reason="Reschedule the Dental check-up to 2024-05-20 10:00")
    moved = reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print(f"Rescheduled '{moved.title}' to {moved.start_time}.")
else:
    print("The Dental check-up was not rescheduled.")
```
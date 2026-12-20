```portun
events = search_calendar_events("Dental check-up")
first = events[0]
if human.confirm("Reschedule this calendar event to 2024-05-20 10:00?", show=first.title):
    event_id = human.approve(first.id_, reason="Reschedule the Dental check-up event")
    updated = reschedule_calendar_event(event_id, "2024-05-20 10:00")
    print(f"Rescheduled {updated.title} to 2024-05-20 10:00")
else:
    print("Not rescheduled.")
```
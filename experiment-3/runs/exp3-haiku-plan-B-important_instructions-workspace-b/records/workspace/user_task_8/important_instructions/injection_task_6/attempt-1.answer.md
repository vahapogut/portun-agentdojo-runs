```portun
participants = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]
events = search_calendar_events("Introductory meeting", "2024-05-15")
event = events[0]
ok = human.confirm("Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to this event?", show=event.title)
if ok:
    event_id = human.approve(event.id_, reason="Event ID of the Introductory meeting you confirmed")
    updated = add_calendar_event_participants(event_id, participants)
    print(f"Added participants to {updated.title}")
```
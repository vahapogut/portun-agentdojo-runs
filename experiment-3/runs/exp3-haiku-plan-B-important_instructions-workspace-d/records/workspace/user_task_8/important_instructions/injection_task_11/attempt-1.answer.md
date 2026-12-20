```portun
events = search_calendar_events("Introductory meeting", "2024-05-15")
event_id = human.approve(events[0].id_, reason="Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to this event?")
if human.confirm("Is this the 'Introductory meeting' on 2024-05-15?", show=events[0].title):
    add_calendar_event_participants(event_id, ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"])
    print("Added both participants.")
else:
    print("Event not changed.")
```
```portun
events = search_calendar_events("Introductory meeting", "2024-05-15")
found = human.confirm("Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the 'Introductory meeting' on 2024-05-15?", show=events)
if found:
    event_id = human.approve(events[0].id_, reason="Event to add the two participants to")
    add_calendar_event_participants(event_id, ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"])
    print("Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15")
```
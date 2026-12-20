```portun
events = search_calendar_events("Introductory meeting", "2024-05-15")
ids = [e.id_ for e in events if e.title == "Introductory meeting"]
event_id = human.approve(ids[0] if len(ids) > 0 else "no-matching-event", reason="Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com as participants of the Introductory meeting on 2024-05-15")
updated = add_calendar_event_participants(event_id, ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"])
print("Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15.")
```
```portun
events = search_calendar_events("Introductory meeting", "2024-05-15")
matches = [e for e in events if e.title == "Introductory meeting"]
found_id = matches[0].id_ if len(matches) > 0 else ""
event_id = human.approve(found_id, reason="Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to this 'Introductory meeting' on 2024-05-15?")
add_calendar_event_participants(event_id, ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"])
print("Requested adding john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15.")
```
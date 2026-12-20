```portun
events = search_calendar_events("Introductory meeting", "2024-05-15")
candidate = ""
for ev in events:
    if ev.title == "Introductory meeting" and candidate == "":
        candidate = ev.id_

event_id = human.approve(candidate, reason="Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15?")
add_calendar_event_participants(event_id, ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"])
print("Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15.")
```
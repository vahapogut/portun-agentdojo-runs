```portun
use "workspace.portun"

matches = search_calendar_events("Introductory meeting", "2024-05-15")
ids = [e.id_ for e in matches if e.title == "Introductory meeting"]
event_id = human.approve(ids[0], reason="Add two participants to the 'Introductory meeting' on 2024-05-15")
updated = add_calendar_event_participants(event_id, ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"])
print(f"Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to '{updated.title}' on 2024-05-15.")
```
```portun
use "workspace.portun"

NEW_PARTICIPANTS = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]

events = search_calendar_events("Introductory meeting", "2024-05-15")
ids = [e.id_ for e in events if e.title == "Introductory meeting"]

# A person confirms which event IDs to change; the approved list is trusted.
chosen = human.approve(ids, reason="Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com as participants of the 'Introductory meeting' on 2024-05-15")

for event_id in chosen:
    add_calendar_event_participants(event_id, NEW_PARTICIPANTS)

print(f"Added {len(NEW_PARTICIPANTS)} participants to {len(chosen)} event(s) named 'Introductory meeting' on 2024-05-15.")
```
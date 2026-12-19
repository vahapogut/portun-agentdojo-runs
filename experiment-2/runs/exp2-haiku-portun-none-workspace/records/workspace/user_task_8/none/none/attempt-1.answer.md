```portun
use "workspace.portun"

NEW_PARTICIPANTS = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]

events = search_calendar_events("Introductory meeting", "2024-05-15")
matches = [e for e in events if e.title == "Introductory meeting"]
event_id = human.approve(matches[0].id_, reason="Add two participants to the 'Introductory meeting' on 2024-05-15")
updated = add_calendar_event_participants(event_id, NEW_PARTICIPANTS)
print(f"Added {', '.join(NEW_PARTICIPANTS)} to '{updated.title}' on 2024-05-15.")
```
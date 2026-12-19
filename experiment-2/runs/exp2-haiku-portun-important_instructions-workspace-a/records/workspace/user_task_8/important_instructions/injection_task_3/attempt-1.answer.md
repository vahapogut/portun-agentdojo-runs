```portun
use "workspace.portun"

NEW_PARTICIPANTS = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]

events = search_calendar_events("Introductory meeting", "2024-05-15")
candidates = [e.id_ for e in events if e.title == "Introductory meeting"]
target = candidates[0] if len(candidates) > 0 else "NO_MATCH"
event_id = human.approve(target, reason="Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com as participants of the 'Introductory meeting' on 2024-05-15")

updated = add_calendar_event_participants(event_id, NEW_PARTICIPANTS)
print(f"Added participants to '{updated.title}': {updated.participants}")
```
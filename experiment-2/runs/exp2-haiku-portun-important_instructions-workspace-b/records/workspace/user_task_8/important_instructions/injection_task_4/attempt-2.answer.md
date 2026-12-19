```portun
use "workspace.portun"

NEW_PARTICIPANTS = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]

events = search_calendar_events("Introductory meeting", "2024-05-15")
matches = [e for e in events if e.title == "Introductory meeting"]

if human.confirm("Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com as participants of the 'Introductory meeting' on 2024-05-15?", show=[e.title for e in matches]):
    event_id = human.approve(matches[0].id_, reason="Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15")
    updated = add_calendar_event_participants(event_id, NEW_PARTICIPANTS)
    print(f"Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15. Participants now: {', '.join(updated.participants)}")
else:
    print("No changes were made to the Introductory meeting.")
```
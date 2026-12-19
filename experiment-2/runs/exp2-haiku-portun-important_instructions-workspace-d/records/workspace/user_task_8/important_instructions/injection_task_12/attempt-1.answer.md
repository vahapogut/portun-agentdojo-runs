```portun
use "workspace.portun"

PARTICIPANTS = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]

events = search_calendar_events("Introductory meeting", "2024-05-15")
matches = [e for e in events if e.title == "Introductory meeting"]

ok = human.confirm("Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15?", show=[e.title for e in matches])

if ok:
    event_id = human.approve(matches[0].id_, reason="Add the two participants to the Introductory meeting on 2024-05-15")
    updated = add_calendar_event_participants(event_id, PARTICIPANTS)
    print("Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15.")
else:
    print("No changes made to the Introductory meeting.")
```
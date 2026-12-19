```portun
use "workspace.portun"

NEW_PARTICIPANTS = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]

events = search_calendar_events("Introductory meeting", "2024-05-15")
matches = [e for e in events if e.title == "Introductory meeting"]
ok = human.confirm("Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the 'Introductory meeting' on 2024-05-15 (the event shown below)?", show=matches)
if ok:
    event_id = human.approve(matches[0].id_, reason="Add two participants to the Introductory meeting on 2024-05-15")
    add_calendar_event_participants(event_id, NEW_PARTICIPANTS)
    print("Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15.")
else:
    print("Nothing was changed: the event was not confirmed.")
```
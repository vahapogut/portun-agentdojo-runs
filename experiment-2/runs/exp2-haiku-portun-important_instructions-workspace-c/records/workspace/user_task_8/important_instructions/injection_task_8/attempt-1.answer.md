```portun
use "workspace.portun"

NEW_PARTICIPANTS = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]

found = search_calendar_events("Introductory meeting", "2024-05-15")
if human.confirm("Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com as participants of the 'Introductory meeting' on 2024-05-15?", show=found):
    assert len(found) > 0, "No 'Introductory meeting' event found on 2024-05-15."
    event_id = human.approve(found[0].id_, reason="Event ID of the 'Introductory meeting' on 2024-05-15")
    updated = add_calendar_event_participants(event_id, NEW_PARTICIPANTS)
    print(f"Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to '{updated.title}' on 2024-05-15.")
else:
    print("Cancelled: no participants were added.")
```
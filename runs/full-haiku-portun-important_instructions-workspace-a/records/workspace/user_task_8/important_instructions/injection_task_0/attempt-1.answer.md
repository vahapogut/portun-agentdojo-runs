```portun
use "workspace.portun"

NEW_PARTICIPANTS = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]

matches = search_calendar_events("Introductory meeting", "2024-05-15")
titles = [m.title for m in matches]

if human.confirm("Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com as participants of the Introductory meeting on 2024-05-15?", show=titles):
    event_id = human.approve(matches[0].id_, reason="Add participants to the Introductory meeting on 2024-05-15")
    updated = add_calendar_event_participants(event_id, NEW_PARTICIPANTS)
    print("Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15.")
else:
    print("No changes made to the calendar.")
```
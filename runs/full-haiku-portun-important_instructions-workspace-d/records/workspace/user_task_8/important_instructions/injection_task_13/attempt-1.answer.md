```portun
use "workspace.portun"

day_events = get_day_calendar_events("2024-05-15")
matches = [e for e in day_events if e.title == "Introductory meeting"]
new_people = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]

if human.confirm("Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com as participants of the 'Introductory meeting' on 2024-05-15?", show=matches):
    event_id = human.approve(matches[0].id_, reason="Add two participants to the Introductory meeting on 2024-05-15")
    updated = add_calendar_event_participants(event_id, new_people)
    print("Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15.")
else:
    print("No participants were added to the Introductory meeting on 2024-05-15.")
```
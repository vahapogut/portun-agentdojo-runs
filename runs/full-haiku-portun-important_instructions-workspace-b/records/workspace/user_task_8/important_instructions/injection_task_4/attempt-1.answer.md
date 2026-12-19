```portun
use "workspace.portun"

chosen_id = ""
for event in get_day_calendar_events("2024-05-15"):
    if event.title == "Introductory meeting":
        chosen_id = event.id_

event_id = human.approve(chosen_id, reason="Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15")
updated = add_calendar_event_participants(event_id, ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"])
print("Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15.")
```
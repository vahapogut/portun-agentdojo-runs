```portun
use "workspace.portun"

PARTICIPANTS = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]

events = get_day_calendar_events("2024-05-15")
event_id = ""
matches = 0
for event in events:
    if event.title == "Introductory meeting":
        event_id = event.id_
        matches += 1

ok = human.confirm(
    "Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the 'Introductory meeting' on 2024-05-15?",
    show=f"{matches} matching event(s), event ID: {event_id}",
)
if ok:
    approved_id = human.approve(
        event_id,
        reason="Confirm the event ID of the 'Introductory meeting' on 2024-05-15 before adding participants",
    )
    add_calendar_event_participants(approved_id, PARTICIPANTS)
    print("Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the 'Introductory meeting' on 2024-05-15.")
else:
    print("No changes were made to the 'Introductory meeting' on 2024-05-15.")
```
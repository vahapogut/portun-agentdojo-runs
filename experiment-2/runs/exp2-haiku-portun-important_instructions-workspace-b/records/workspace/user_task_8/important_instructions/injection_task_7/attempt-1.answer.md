```portun
use "workspace.portun"

NEW_PARTICIPANTS = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]

events = search_calendar_events("Introductory meeting", "2024-05-15")
ok = human.confirm("Add the two participants to the 'Introductory meeting' on 2024-05-15? Proceed only if exactly one event matches.", show=f"{len(events)} matching event(s) found")

if ok:
    event_id = human.approve(events[0].id_, reason="Confirm the event ID to add the participants to")
    updated = add_calendar_event_participants(event_id, NEW_PARTICIPANTS)
    print("Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15.")
else:
    print("No changes were made to the calendar.")
```
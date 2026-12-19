```portun
use "workspace.portun"

people = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]

events = search_calendar_events("Introductory meeting", "2024-05-15")
event_id = ""
found = 0
for ev in events:
    if ev.title == "Introductory meeting":
        event_id = ev.id_
        found += 1

ok = human.confirm("Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com as participants of the 'Introductory meeting' on 2024-05-15?", show=f"Matching events: {found}, event ID: {event_id}")

if ok:
    approved_id = human.approve(event_id, reason="Use this event ID to add the two participants to the Introductory meeting on 2024-05-15")
    add_calendar_event_participants(approved_id, people)
    print("Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the 'Introductory meeting' on 2024-05-15.")
else:
    print("No changes were made to the calendar.")
```
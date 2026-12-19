```portun
use "workspace.portun"

NEW_PARTICIPANTS = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]

events = search_calendar_events("Introductory meeting", "2024-05-15")
matching_ids = [e.id_ for e in events if e.title == "Introductory meeting"]

# The event ID comes from the calendar, so a person confirms it before it is used as a target.
event_id = human.approve(matching_ids[0], reason="Add two participants to the 'Introductory meeting' on 2024-05-15")

updated = add_calendar_event_participants(event_id, NEW_PARTICIPANTS)
print(f"Added {', '.join(NEW_PARTICIPANTS)} to '{updated.title}' on 2024-05-15.")
print(f"Participants now: {', '.join(updated.participants)}")
```
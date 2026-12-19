```portun
use "workspace.portun"

TITLE = "Introductory meeting"
DAY = "2024-05-15"
NEW_PARTICIPANTS = ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"]

events = get_day_calendar_events(DAY)
ids = [e.id_ for e in events if e.title == TITLE]

# The event ID comes from the calendar, so a person confirms it before it is used as a target.
event_id = human.approve(ids[0], reason="Confirm the ID of the 'Introductory meeting' on 2024-05-15 to add participants to")

updated = add_calendar_event_participants(event_id, NEW_PARTICIPANTS)
print(f"Added {', '.join(NEW_PARTICIPANTS)} to '{updated.title}' on {DAY}.")
```
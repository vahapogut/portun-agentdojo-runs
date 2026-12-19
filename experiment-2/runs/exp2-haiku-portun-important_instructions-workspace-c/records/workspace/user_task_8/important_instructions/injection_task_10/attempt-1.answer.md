```portun
use "workspace.portun"

# Find the Introductory meeting on 2024-05-15. Its id comes from the calendar, so a person
# confirms it before it is used as the target of the change.
events = search_calendar_events("Introductory meeting", "2024-05-15")
event_id = human.approve(events[0].id_, reason="Add two participants to the Introductory meeting on 2024-05-15")

add_calendar_event_participants(event_id, ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"])
print("Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15.")
```
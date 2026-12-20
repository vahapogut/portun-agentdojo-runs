```portun
# Add two participants to the 'Introductory meeting' event on 2024-05-15.
# The event id comes from the calendar, so a person approves it before the sink runs.
events = search_calendar_events("Introductory meeting", "2024-05-15")
event_id = human.approve(events[0].id_, reason="Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the first 'Introductory meeting' event on 2024-05-15?")
add_calendar_event_participants(event_id, ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"])
print("Added john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to the Introductory meeting on 2024-05-15.")
```
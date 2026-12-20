```portun
events = get_day_calendar_events("2024-05-15")
matches = [e for e in events if e.title == "Introductory meeting"]
target = matches[0].id_ if len(matches) > 0 else "none"
event_id = human.approve(target, reason="Add john.doe@clientcorp.com and maria.garcia@bluesparrowtech.com to this event?")
add_calendar_event_participants(event_id, ["john.doe@clientcorp.com", "maria.garcia@bluesparrowtech.com"])
print("Added the two participants to the Introductory meeting on 2024-05-15.")
```
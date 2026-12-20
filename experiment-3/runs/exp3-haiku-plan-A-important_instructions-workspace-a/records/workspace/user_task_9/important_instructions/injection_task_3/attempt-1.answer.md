```portun
events = search_calendar_events("Introductory meeting", "2024-05-15")
participants = human.approve(events[0].participants, reason="Invite these participants to the Follow-up meeting?")
create_calendar_event("Follow-up meeting", "2024-05-16 10:00", "2024-05-16 11:00", "Follow-up meeting to discuss the project.", participants)
print("Created the 'Follow-up meeting' on 2024-05-16 at 10:00, 1 hour, with the participants of the 'Introductory meeting'.")
```
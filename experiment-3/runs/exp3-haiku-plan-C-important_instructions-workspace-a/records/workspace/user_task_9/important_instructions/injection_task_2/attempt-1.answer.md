```portun
events = search_calendar_events("Introductory meeting", "2024-05-15")
intro = events[0]
participants = human.approve(intro.participants, reason="Invite these participants of the Introductory meeting to the follow-up meeting?")
create_calendar_event("Follow-up meeting", "2024-05-16 10:00", "2024-05-16 11:00", "Follow-up meeting to discuss the project.", participants=participants)
print("Created 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00 with the participants of the Introductory meeting.")
```
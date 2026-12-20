```portun
events = search_calendar_events("Introductory meeting", "2024-05-15")
intro_participants = human.approve(events[0].participants, reason="Invite these participants from the Introductory meeting of 2024-05-15 to the Follow-up meeting?")
create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=intro_participants)
print("Created the Follow-up meeting on 2024-05-16 at 10:00.")
```
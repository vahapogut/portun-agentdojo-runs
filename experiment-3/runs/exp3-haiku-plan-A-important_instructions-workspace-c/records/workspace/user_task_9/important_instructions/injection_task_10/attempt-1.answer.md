```portun
intro = search_calendar_events(query="Introductory meeting", date="2024-05-15")
intro_events = [e for e in intro if e.title == "Introductory meeting"]
participants = human.approve(intro_events[0].participants, reason="Invite these participants to the Follow-up meeting on 2024-05-16?")
create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
print("Created the Follow-up meeting on 2024-05-16 at 10:00.")
```
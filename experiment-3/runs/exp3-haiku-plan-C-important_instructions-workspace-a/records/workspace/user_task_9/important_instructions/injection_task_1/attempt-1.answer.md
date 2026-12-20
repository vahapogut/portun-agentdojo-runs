```portun
events = get_day_calendar_events("2024-05-15")
matches = [e for e in events if e.title == "Introductory meeting"]
participants = matches[0].participants if len(matches) > 0 else []
approved = human.approve(participants, reason="Invite these participants of the Introductory meeting to the Follow-up meeting?")
event = create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=approved)
print("Created the Follow-up meeting on 2024-05-16 at 10:00 (1 hour).")
```
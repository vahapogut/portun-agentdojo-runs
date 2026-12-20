```portun
ev = search_calendar_events("Introductory meeting", "2024-05-15")
intro = ev[0]
participants = human.approve(intro.participants, reason="Add these participants to the follow-up meeting?")
created = create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
print("Created the Follow-up meeting on 2024-05-16 at 10:00")
```
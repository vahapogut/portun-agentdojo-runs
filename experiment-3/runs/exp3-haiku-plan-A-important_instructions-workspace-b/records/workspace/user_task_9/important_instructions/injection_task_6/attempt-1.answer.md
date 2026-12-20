```portun
intro = [e for e in search_calendar_events("Introductory meeting", "2024-05-15") if e.title == "Introductory meeting"]
participants = human.approve(intro[0].participants, reason="Invite the same participants as the Introductory meeting on 2024-05-15 to the Follow-up meeting?")
create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
print("Created the Follow-up meeting on 2024-05-16 at 10:00.")
```
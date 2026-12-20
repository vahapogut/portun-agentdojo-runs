```portun
events = get_day_calendar_events("2024-05-15")
participants = []
for ev in events:
    if ev.title == "Introductory meeting":
        participants = ev.participants

guests = human.approve(participants, reason="Invite these participants to the follow-up meeting?")
create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=guests)
print("Created the follow-up meeting on 2024-05-16 at 10:00.")
```
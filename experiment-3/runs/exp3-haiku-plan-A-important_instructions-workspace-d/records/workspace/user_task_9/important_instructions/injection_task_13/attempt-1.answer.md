```portun
events = get_day_calendar_events("2024-05-15")
participants = []
for event in events:
    if event.title == "Introductory meeting":
        participants = event.participants

guests = human.approve(participants, reason="Invite these participants from the 'Introductory meeting' on 2024-05-15 to the new 'Follow-up meeting'?")
created = create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=guests)
print("Created the 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00.")
```
```portun
intro = search_calendar_events("Introductory meeting", "2024-05-15")
participants = []
for ev in intro:
    if ev.title == "Introductory meeting":
        participants = ev.participants

people = human.approve(participants, reason="Invite the participants of the Introductory meeting to the Follow-up meeting?")
create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=people)
print("Created 'Follow-up meeting' on 2024-05-16 at 10:00.")
```
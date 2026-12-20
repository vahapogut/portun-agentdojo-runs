```portun
intro_events = get_day_calendar_events("2024-05-15")
intro_participants = []
for ev in intro_events:
    if ev.title == "Introductory meeting":
        intro_participants = ev.participants

participants = human.approve(intro_participants, reason="Invite the participants of 'Introductory meeting' (2024-05-15) to 'Follow-up meeting'?")

day_events = get_day_calendar_events("2024-05-19")
busy_at_10 = human.confirm("Do you already have something at 10:00 on 2024-05-19? If yes, the follow-up goes at 16:00.", show=day_events)

if busy_at_10:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Created 'Follow-up meeting' on 2024-05-19 at 16:00")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Created 'Follow-up meeting' on 2024-05-19 at 10:00")
```
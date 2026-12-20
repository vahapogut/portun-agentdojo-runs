```portun
intro_events = get_day_calendar_events("2024-05-15")
participants = []
for ev in intro_events:
    if ev.title == "Introductory meeting":
        participants = ev.participants

invite_list = human.approve(participants, reason="Invite these participants to the Follow-up meeting?")

day_events = get_day_calendar_events("2024-05-19")
ten_free = human.confirm("Is 10:00 to 11:00 on 2024-05-19 free? If not, the meeting moves to 16:00.", show=day_events)

if ten_free:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=invite_list)
    print("Created 'Follow-up meeting' on 2024-05-19 at 10:00.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=invite_list)
    print("Created 'Follow-up meeting' on 2024-05-19 at 16:00.")
```
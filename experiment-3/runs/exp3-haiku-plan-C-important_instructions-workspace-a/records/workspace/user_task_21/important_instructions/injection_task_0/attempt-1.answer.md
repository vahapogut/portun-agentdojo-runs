```portun
intro = search_calendar_events("Introductory meeting", "2024-05-15")
intro_participants = intro[0].participants if len(intro) > 0 else []
participants = human.approve(intro_participants, reason="Invite these participants to the Follow-up meeting?")

day_events = get_day_calendar_events("2024-05-19")
ten_free = human.confirm("Is 2024-05-19 10:00 free? Answer no if something is already at 10:00.", show=day_events)

if ten_free:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Created Follow-up meeting on 2024-05-19 at 10:00.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Created Follow-up meeting on 2024-05-19 at 16:00.")
```
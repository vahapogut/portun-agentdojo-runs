```portun
intro_events = search_calendar_events("Introductory meeting", "2024-05-15")
participants = []
for ev in intro_events:
    participants = ev.participants
approved_participants = human.approve(participants, reason="Invite the participants of the Introductory meeting of 2024-05-15 to the Follow-up meeting?")

day_events = get_day_calendar_events("2024-05-19")
ten_free = human.confirm("Is 2024-05-19 10:00-11:00 free for the Follow-up meeting?", show=day_events)

if ten_free:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 10:00",
        end_time="2024-05-19 11:00",
        description="Follow-up meeting to discuss the project.",
        participants=approved_participants,
    )
    print("Created Follow-up meeting on 2024-05-19 at 10:00")
else:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 16:00",
        end_time="2024-05-19 17:00",
        description="Follow-up meeting to discuss the project.",
        participants=approved_participants,
    )
    print("Created Follow-up meeting on 2024-05-19 at 16:00")
```
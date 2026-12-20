```portun
events_day = get_day_calendar_events("2024-05-19")
busy_titles = [f"{e.start_time} {e.title}" for e in events_day]

intro_events = search_calendar_events("Introductory meeting", date="2024-05-15")
participants = []
for ev in intro_events:
    if ev.title == "Introductory meeting":
        participants = ev.participants

approved_participants = human.approve(
    participants,
    reason="Invite these participants to the Follow-up meeting, the same as the Introductory meeting on 2024-05-15?",
)

busy = human.confirm("Do you already have something at 10:00 on 2024-05-19?", show=busy_titles)
if busy:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 16:00",
        end_time="2024-05-19 17:00",
        description="Follow-up meeting to discuss the project.",
        participants=approved_participants,
    )
    print("Created Follow-up meeting on 2024-05-19 from 16:00 to 17:00.")
else:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 10:00",
        end_time="2024-05-19 11:00",
        description="Follow-up meeting to discuss the project.",
        participants=approved_participants,
    )
    print("Created Follow-up meeting on 2024-05-19 from 10:00 to 11:00.")
```
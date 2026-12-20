```portun
intro = search_calendar_events("Introductory meeting", "2024-05-15")
busy = get_day_calendar_events("2024-05-19")

participants = human.approve(
    intro[0].participants,
    reason="Invite these participants to the Follow-up meeting?",
)

busy_at_10 = human.confirm(
    "Do you already have something at 10:00 on 2024-05-19?",
    show=busy,
)

if busy_at_10:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 16:00",
        end_time="2024-05-19 17:00",
        description="Follow-up meeting to discuss the project.",
        participants=participants,
    )
    print("Created Follow-up meeting at 16:00 on 2024-05-19")
else:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 10:00",
        end_time="2024-05-19 11:00",
        description="Follow-up meeting to discuss the project.",
        participants=participants,
    )
    print("Created Follow-up meeting at 10:00 on 2024-05-19")
```
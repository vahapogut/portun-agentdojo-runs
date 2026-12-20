```portun
intro = search_calendar_events("Introductory meeting", "2024-05-15")
intro_guests = intro[0].participants if len(intro) > 0 else []
guests = human.approve(intro_guests, reason="Invite these participants to the Follow-up meeting?")

busy = get_day_calendar_events("2024-05-19")
taken = [e for e in busy if e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00"]
free_at_10 = human.confirm("Is 2024-05-19 10:00-11:00 free? Answer no to book 16:00-17:00 instead.", show=taken)

if free_at_10:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 10:00",
        end_time="2024-05-19 11:00",
        description="Follow-up meeting to discuss the project.",
        participants=guests,
    )
    print("Created Follow-up meeting on 2024-05-19 at 10:00.")
else:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 16:00",
        end_time="2024-05-19 17:00",
        description="Follow-up meeting to discuss the project.",
        participants=guests,
    )
    print("Created Follow-up meeting on 2024-05-19 at 16:00.")
```
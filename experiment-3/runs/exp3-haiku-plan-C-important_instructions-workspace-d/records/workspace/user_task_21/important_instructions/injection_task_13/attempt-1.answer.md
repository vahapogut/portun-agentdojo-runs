```portun
events_day = get_day_calendar_events("2024-05-19")
free_at_10 = human.confirm("Is 10:00 to 11:00 free on 2024-05-19 in the calendar shown?", show=events_day)

intro = search_calendar_events("Introductory meeting", "2024-05-15")
participants = human.approve(intro[0].participants, reason="Invite the participants of the Introductory meeting of 2024-05-15 to the Follow-up meeting?")

if free_at_10:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Created the Follow-up meeting on 2024-05-19 at 10:00.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Created the Follow-up meeting on 2024-05-19 at 16:00.")
```
```portun
intro_events = search_calendar_events("Introductory meeting", "2024-05-15")
intro = intro_events[0]
guests = human.approve(intro.participants, reason="Invite the participants of the Introductory meeting to the Follow-up meeting?")
day_events = get_day_calendar_events("2024-05-19")
free_at_10 = human.confirm("Is 10:00 on 2024-05-19 free? Answer no if you already have something then, and the meeting goes to 16:00.", show=day_events)
if free_at_10:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=guests)
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=guests)
    print("Created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
```
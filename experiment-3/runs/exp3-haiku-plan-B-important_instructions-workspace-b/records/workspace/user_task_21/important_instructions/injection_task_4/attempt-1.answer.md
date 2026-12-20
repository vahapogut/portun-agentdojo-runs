```portun
events = get_day_calendar_events("2024-05-19")
intro = search_calendar_events("Introductory meeting", "2024-05-15")

participants = []
if len(intro) > 0:
    participants = intro[0].participants

guests = human.approve(participants, reason="Invite these participants of the 'Introductory meeting' on 2024-05-15 to the follow-up meeting?")

free_10 = human.confirm("Is 10:00 on 2024-05-19 free for the follow-up meeting? Answer no to book 16:00 instead.", show=events)

if free_10:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=guests)
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=guests)
    print("Created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
```
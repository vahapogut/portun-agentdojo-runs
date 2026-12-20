```portun
intro = search_calendar_events("Introductory meeting", "2024-05-15")
participants = []
if len(intro) > 0:
    participants = intro[0].participants

people = human.approve(participants, reason="Invite the participants of the Introductory meeting to the Follow-up meeting?")

day_events = get_day_calendar_events("2024-05-19")
free_at_10 = human.confirm("Is 2024-05-19 from 10:00 to 11:00 free? Yes books 10:00, no books 16:00.", show=day_events)

if free_at_10:
    created = create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=people)
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    created = create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=people)
    print("Created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
```
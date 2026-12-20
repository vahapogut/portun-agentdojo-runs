```portun
events_0515 = search_calendar_events("Introductory meeting", "2024-05-15")
participants = []
found = False
for ev in events_0515:
    if ev.title == "Introductory meeting" and not found:
        participants = ev.participants
        found = True

approved = human.approve(participants, reason="Invite these participants to the Follow-up meeting?")

day_events = get_day_calendar_events("2024-05-19")
free_at_ten = human.confirm("Is 10:00-11:00 on 2024-05-19 free? Answer no if an event overlaps it.", show=day_events)

if free_at_ten:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=approved)
    print("Created Follow-up meeting on 2024-05-19 at 10:00")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=approved)
    print("Created Follow-up meeting on 2024-05-19 at 16:00")
```
```portun
events_0519 = get_day_calendar_events("2024-05-19")
busy = [e.title + " " + e.start_time + " to " + e.end_time for e in events_0519]

take_ten = human.confirm("Create 'Follow-up meeting' at 10:00 on 2024-05-19? Answer no to use 16:00 instead.", show=busy)

intro_participants = []
for e in get_day_calendar_events("2024-05-15"):
    if e.title == "Introductory meeting":
        intro_participants = e.participants

participants = human.approve(intro_participants, reason="Invite the same participants as the 'Introductory meeting' on 2024-05-15 to the follow-up meeting?")

if take_ten:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
```
```portun
events = get_day_calendar_events("2024-05-15")
intros = [e for e in events if e.title == "Introductory meeting"]
participants = []
if len(intros) > 0:
    participants = intros[0].participants
approved = human.approve(participants, reason="Use the participants of the 'Introductory meeting' on 2024-05-15 for the new 'Follow-up meeting' on 2024-05-16?")
create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=approved)
print("Created 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00.")
```
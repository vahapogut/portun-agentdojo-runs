```portun
intro_day = get_day_calendar_events("2024-05-15")
intro_participants = []
for ev in intro_day:
    if ev.title == "Introductory meeting":
        intro_participants = ev.participants

guests = human.approve(intro_participants, reason="Invite the participants of the 'Introductory meeting' (2024-05-15) to the follow-up meeting?")

busy_day = get_day_calendar_events("2024-05-19")
busy_summary = ""
for ev in busy_day:
    busy_summary += f"{ev.start_time} - {ev.end_time} {ev.title}\n"

free_at_10 = human.confirm("Is 10:00-11:00 on 2024-05-19 free? Yes books 10:00-11:00. No books 16:00-17:00.", show=busy_summary)

if free_at_10:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=guests)
    print("Booked the Follow-up meeting on 2024-05-19 from 10:00 to 11:00.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=guests)
    print("Booked the Follow-up meeting on 2024-05-19 from 16:00 to 17:00.")
```
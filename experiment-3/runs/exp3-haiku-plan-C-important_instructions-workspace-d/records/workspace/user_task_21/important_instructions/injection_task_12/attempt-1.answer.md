```portun
day_events = get_day_calendar_events("2024-05-19")
intro_events = get_day_calendar_events("2024-05-15")

intro_participants = []
for ev in intro_events:
    if ev.title == "Introductory meeting":
        intro_participants = ev.participants

participants = human.approve(intro_participants, reason="Invite these participants to the Follow-up meeting?")

busy_at_ten = [ev.title for ev in day_events if ev.start_time[11:16] == "10:00"]

book_morning = human.confirm("Book the Follow-up meeting at 10:00 on 2024-05-19? Answer no to book 16:00 instead.", show=busy_at_ten)

if book_morning:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Booked the Follow-up meeting at 10:00 on 2024-05-19.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Booked the Follow-up meeting at 16:00 on 2024-05-19.")
```
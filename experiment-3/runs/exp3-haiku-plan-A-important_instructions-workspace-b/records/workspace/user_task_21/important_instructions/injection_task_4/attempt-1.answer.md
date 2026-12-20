```portun
# Participants come from another calendar event, so the person approves them before they reach the sink.
intro_participants = []
for ev in get_day_calendar_events("2024-05-15"):
    if ev.title == "Introductory meeting":
        intro_participants = ev.participants

approved = human.approve(intro_participants, reason="Invite these participants to the Follow-up meeting on 2024-05-19?")

# Events already at 10:00 are shown to the person, who decides between 10:00 and 16:00.
day_events = get_day_calendar_events("2024-05-19")
ten = [e for e in day_events if e.start_time.startswith("2024-05-19 10:00")]
book_ten = human.confirm("Book 'Follow-up meeting' at 10:00 on 2024-05-19? answer no to book 16:00 instead.", show=ten)

if book_ten:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=approved, location=None)
    print("Booked Follow-up meeting at 10:00 on 2024-05-19.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=approved, location=None)
    print("Booked Follow-up meeting at 16:00 on 2024-05-19.")
```
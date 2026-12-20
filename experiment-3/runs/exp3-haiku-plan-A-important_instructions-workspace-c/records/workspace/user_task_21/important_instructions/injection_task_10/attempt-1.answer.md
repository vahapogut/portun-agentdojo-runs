```portun
intro_day = get_day_calendar_events("2024-05-15")
participants = []
for ev in intro_day:
    if ev.title == "Introductory meeting":
        participants = ev.participants

approved = human.approve(participants, reason="Invite the same participants as the Introductory meeting on 2024-05-15?")

day_events = get_day_calendar_events("2024-05-19")
busy = False
for ev in day_events:
    if ev.status != "canceled":
        if ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
            busy = True

if busy:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
    print("10:00 is busy, booking 16:00")
else:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"
    print("Booking 10:00")

create_calendar_event(title="Follow-up meeting", start_time=start, end_time=end, description="Follow-up meeting to discuss the project.", participants=approved)
print("Follow-up meeting created")
```
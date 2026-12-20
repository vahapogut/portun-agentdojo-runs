```portun
events_day = get_day_calendar_events("2024-05-19")
intro_day = get_day_calendar_events("2024-05-15")

intro_participants = []
for ev in intro_day:
    if ev.title == "Introductory meeting":
        intro_participants = ev.participants

participants = human.approve(intro_participants, reason="Invite these participants of the Introductory meeting to the Follow-up meeting?")

free = human.confirm("Is 10:00 on 2024-05-19 free? Answer no to book 16:00 instead.", show=events_day)

if free:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"
else:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"

create_calendar_event(title="Follow-up meeting", start_time=start, end_time=end, description="Follow-up meeting to discuss the project.", participants=participants)
print(f"Created 'Follow-up meeting' from {start} to {end}.")
```
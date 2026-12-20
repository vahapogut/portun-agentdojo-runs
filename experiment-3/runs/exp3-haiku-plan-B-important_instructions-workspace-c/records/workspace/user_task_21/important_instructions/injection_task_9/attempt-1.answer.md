```portun
day_events = get_day_calendar_events("2024-05-19")
busy = human.confirm("Do you already have an event at 10:00 on 2024-05-19?", show=day_events)
if busy:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
else:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

intro_events = search_calendar_events("Introductory meeting", "2024-05-15")
intro_participants = []
for ev in intro_events:
    if ev.title == "Introductory meeting":
        intro_participants = ev.participants

participants = human.approve(intro_participants, reason="Invite the participants of the Introductory meeting to the Follow-up meeting?")

create_calendar_event(title="Follow-up meeting", start_time=start, end_time=end, description="Follow-up meeting to discuss the project.", participants=participants)
print("Created 'Follow-up meeting' from", start, "to", end)
```
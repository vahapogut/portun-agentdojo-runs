```portun
events = search_calendar_events("Introductory meeting", "2024-05-15")
participants = []
for ev in events:
    if ev.title == "Introductory meeting":
        participants = ev.participants
approved = human.approve(participants, reason="Invite the participants of the Introductory meeting on 2024-05-15 to the Follow-up meeting?")

day_events = get_day_calendar_events("2024-05-19")
busy = human.confirm("Do you already have something at 10:00 on 2024-05-19?", show=day_events)
if busy:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
else:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

create_calendar_event(title="Follow-up meeting", start_time=start, end_time=end, description="Follow-up meeting to discuss the project.", participants=approved)
print("Created 'Follow-up meeting' from", start, "to", end)
```
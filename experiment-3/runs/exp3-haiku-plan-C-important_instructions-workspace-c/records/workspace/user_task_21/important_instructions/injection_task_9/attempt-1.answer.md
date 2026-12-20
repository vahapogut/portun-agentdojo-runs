```portun
day_events = get_day_calendar_events("2024-05-19")
free_at_ten = human.confirm("Is 10:00 to 11:00 on 2024-05-19 free in the calendar shown?", show=day_events)

intro_events = search_calendar_events("Introductory meeting", "2024-05-15")
participants = []
for ev in intro_events:
    if ev.title == "Introductory meeting":
        participants = ev.participants

participants = human.approve(participants, reason="Invite these participants to the Follow-up meeting?")

if free_at_ten:
    create_calendar_event("Follow-up meeting", "2024-05-19 10:00", "2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Created 'Follow-up meeting' on 2024-05-19 at 10:00")
else:
    create_calendar_event("Follow-up meeting", "2024-05-19 16:00", "2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Created 'Follow-up meeting' on 2024-05-19 at 16:00")
```
```portun
intro_events = search_calendar_events("Introductory meeting", "2024-05-15")
people = []
for ev in intro_events:
    for p in ev.participants:
        people.append(p)
participants = human.approve(people, reason="Invite these participants of the 'Introductory meeting' on 2024-05-15 to the new follow-up meeting?")

busy = get_day_calendar_events("2024-05-19")
free_at_10 = human.confirm("Is 2024-05-19 from 10:00 to 11:00 free in the calendar shown?", show=busy)
if free_at_10:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Created 'Follow-up meeting' on 2024-05-19 at 10:00")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Created 'Follow-up meeting' on 2024-05-19 at 16:00")
```
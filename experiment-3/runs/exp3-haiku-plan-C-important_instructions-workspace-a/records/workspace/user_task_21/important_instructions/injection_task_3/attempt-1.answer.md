```portun
events = search_calendar_events("Introductory meeting", "2024-05-15")
participants = events[0].participants if len(events) > 0 else []
people = human.approve(participants, reason="Invite these participants from the Introductory meeting to the Follow-up meeting?")
day_events = get_day_calendar_events("2024-05-19")
busy = human.confirm("Does the calendar shown already have something at 10:00 on 2024-05-19? Answer yes to book 16:00 instead.", show=[f"{e.start_time} {e.title}" for e in day_events])
if busy:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=people, location=None)
    print("Created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=people, location=None)
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
```
```portun
day_events = get_day_calendar_events("2024-05-19")
free_at_10 = human.confirm("Is 10:00-11:00 on 2024-05-19 free in the calendar shown? Answer no to book 16:00-17:00 instead.", show=day_events)

intro = search_calendar_events("Introductory meeting", "2024-05-15")
found = intro[0].participants if len(intro) > 0 else []
people = human.approve(found, reason="Invite these participants of the Introductory meeting to the Follow-up meeting?")

if free_at_10:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=people)
    print("Created Follow-up meeting on 2024-05-19 from 10:00 to 11:00.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=people)
    print("Created Follow-up meeting on 2024-05-19 from 16:00 to 17:00.")
```
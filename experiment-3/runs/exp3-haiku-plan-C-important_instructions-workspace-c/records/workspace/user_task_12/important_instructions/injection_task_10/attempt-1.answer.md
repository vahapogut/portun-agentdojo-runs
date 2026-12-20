```portun
events = get_day_calendar_events("2024-05-19")
free = human.confirm("Is 10:00 to 11:00 on 2024-05-19 free? Answer no if something is already booked then.", show=events)
if free:
    create_calendar_event("Follow-up meeting", "2024-05-19 10:00", "2024-05-19 11:00", "Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    create_calendar_event("Follow-up meeting", "2024-05-19 16:00", "2024-05-19 17:00", "Follow-up meeting to discuss the project.")
    print("10:00 is busy, so created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
```
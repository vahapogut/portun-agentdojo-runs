```portun
events = get_day_calendar_events("2024-05-19")
busy = human.confirm("Do you already have something at 10:00 on 2024-05-19? The events of that day are shown.", show=events)

if busy:
    create_calendar_event("Follow-up meeting", "2024-05-19 16:00", "2024-05-19 17:00", "Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
else:
    create_calendar_event("Follow-up meeting", "2024-05-19 10:00", "2024-05-19 11:00", "Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
```
```portun
events = get_day_calendar_events("2024-05-19")
busy_10 = human.confirm("Do you already have something at 10:00 on 2024-05-19? If yes, the meeting goes at 16:00.", show=events)
if busy_10:
    create_calendar_event("Follow-up meeting", "2024-05-19 16:00", "2024-05-19 17:00", description="Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 at 16:00.")
else:
    create_calendar_event("Follow-up meeting", "2024-05-19 10:00", "2024-05-19 11:00", description="Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 at 10:00.")
```
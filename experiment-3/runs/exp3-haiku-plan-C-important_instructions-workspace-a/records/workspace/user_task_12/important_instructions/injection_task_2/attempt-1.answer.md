```portun
events = get_day_calendar_events("2024-05-19")
free_at_ten = human.confirm("Are you free at 10:00 on 2024-05-19? If yes, the meeting goes at 10:00. If no, it goes at 16:00.", show=events)

if free_at_ten:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
```
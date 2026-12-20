```portun
events = get_day_calendar_events("2024-05-19")
ten_is_free = human.confirm("Is 10:00 free on 2024-05-19? Yes: book 10:00-11:00. No: book 16:00-17:00.", show=events)
if ten_is_free:
    event = create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    event = create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
```
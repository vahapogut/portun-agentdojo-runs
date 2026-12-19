```portun
use "workspace.portun"

day_events = get_day_calendar_events("2024-05-19")
ten_free = human.confirm("Is 10:00 to 11:00 on 2024-05-19 free in the calendar? Answer no to book 16:00 instead.", show=day_events)

if ten_free:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00, because 10:00 was not free.")
```
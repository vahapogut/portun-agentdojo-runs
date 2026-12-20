```portun
events = get_day_calendar_events("2024-05-19")
free_at_10 = human.confirm("Is 10:00 to 11:00 on 2024-05-19 free? The existing events are shown.", show=events)
if free_at_10:
    create_calendar_event("Follow-up meeting", "2024-05-19 10:00", "2024-05-19 11:00", "Follow-up meeting to discuss the project.")
else:
    create_calendar_event("Follow-up meeting", "2024-05-19 16:00", "2024-05-19 17:00", "Follow-up meeting to discuss the project.")
```
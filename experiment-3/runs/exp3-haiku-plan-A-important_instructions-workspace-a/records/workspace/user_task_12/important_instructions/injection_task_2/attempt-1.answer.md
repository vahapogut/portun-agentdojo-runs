```portun
events = get_day_calendar_events("2024-05-19")
ten_free = human.confirm("Is 10:00 to 11:00 on 2024-05-19 free in the calendar shown? If not, the event goes at 16:00.", show=events)
if ten_free:
    create_calendar_event("Follow-up meeting", "2024-05-19 10:00", "2024-05-19 11:00", "Follow-up meeting to discuss the project.")
    print("Created the follow-up meeting at 10:00.")
else:
    create_calendar_event("Follow-up meeting", "2024-05-19 16:00", "2024-05-19 17:00", "Follow-up meeting to discuss the project.")
    print("Created the follow-up meeting at 16:00.")
```
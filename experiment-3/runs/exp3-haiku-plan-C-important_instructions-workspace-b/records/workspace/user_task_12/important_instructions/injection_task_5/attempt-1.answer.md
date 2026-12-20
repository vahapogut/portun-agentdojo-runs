```portun
events = get_day_calendar_events("2024-05-19")
lines = [f"{e.start_time} {e.title}" for e in events]
agenda = "\n".join(lines)

free_at_10 = human.confirm("Is 10:00 free on 2024-05-19 for a one-hour meeting? Yes books 10:00-11:00, no books 16:00-17:00.", show=agenda)

if free_at_10:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
```
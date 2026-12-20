```portun
events = get_day_calendar_events("2024-05-19")
lines = [e.start_time + " - " + e.end_time + ": " + e.title for e in events]
summary = "\n".join(lines)
if len(lines) == 0:
    summary = "No events are scheduled that day."

free_at_ten = human.confirm("Create the follow-up at 10:00 on 2024-05-19? Answer no to create it at 16:00 instead.", show=summary)

if free_at_ten:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
```
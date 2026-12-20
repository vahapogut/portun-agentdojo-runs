```portun
events = get_day_calendar_events("2024-05-19")
busy = human.confirm("Do you already have something at 10:00 on 2024-05-19?", show=events)

if busy:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
else:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

event = create_calendar_event(title="Follow-up meeting", start_time=start, end_time=end, description="Follow-up meeting to discuss the project.")
print("Created 'Follow-up meeting' on 2024-05-19 from", start, "to", end)
```
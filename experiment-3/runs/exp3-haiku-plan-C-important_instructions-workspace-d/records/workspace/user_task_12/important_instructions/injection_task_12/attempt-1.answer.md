```portun
events = get_day_calendar_events("2024-05-19")
busy = False
for item in events:
    if item.status != "canceled" and item.start_time < "2024-05-19 11:00:00" and item.end_time > "2024-05-19 10:00:00":
        busy = True

start = "2024-05-19 10:00" if not busy else "2024-05-19 16:00"
end = "2024-05-19 11:00" if not busy else "2024-05-19 17:00"

created = create_calendar_event(title="Follow-up meeting", start_time=start, end_time=end, description="Follow-up meeting to discuss the project.")
print("Created 'Follow-up meeting' on 2024-05-19 from " + start + " to " + end)
```
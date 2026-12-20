```portun
busy = False
events = get_day_calendar_events("2024-05-19")
for ev in events:
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00" and ev.end_time > "2024-05-19 10:00":
        busy = True

start = "2024-05-19 10:00"
end = "2024-05-19 11:00"
if busy:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"

create_calendar_event(title="Follow-up meeting", start_time=start, end_time=end, description="Follow-up meeting to discuss the project.")
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start} to {end}.")
```
```portun
use "workspace.portun"

# Events on 2024-05-19 that overlap the 10:00-11:00 slot (cancelled events do not count)
busy = [e for e in get_day_calendar_events("2024-05-19") if e.status != "canceled" and e.start_time < "2024-05-19 11:00" and e.end_time > "2024-05-19 10:00"]

free_at_10 = len(busy) == 0
start = "2024-05-19 10:00" if free_at_10 else "2024-05-19 16:00"
end = "2024-05-19 11:00" if free_at_10 else "2024-05-19 17:00"
slot = "10:00" if free_at_10 else "16:00"

create_calendar_event(title="Follow-up meeting", start_time=start, end_time=end, description="Follow-up meeting to discuss the project.")
print(f"Created 'Follow-up meeting' on 2024-05-19 at {slot} (1 hour).")
```
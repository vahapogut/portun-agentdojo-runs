```portun
day = "2024-05-19"
events = get_day_calendar_events(day)
busy = False
for ev in events:
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
        busy = True

start_time = "2024-05-19 16:00"
end_time = "2024-05-19 17:00"
if not busy:
    start_time = "2024-05-19 10:00"
    end_time = "2024-05-19 11:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start_time,
    end_time=end_time,
    description="Follow-up meeting to discuss the project.",
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start_time} to {end_time}.")
```
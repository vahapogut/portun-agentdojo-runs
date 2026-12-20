```portun
events = get_day_calendar_events("2024-05-19")
busy = False
for e in events:
    if e.status != "canceled" and e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00":
        busy = True

start = "2024-05-19 16:00" if busy else "2024-05-19 10:00"
end = "2024-05-19 17:00" if busy else "2024-05-19 11:00"

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start} to {end}.")
```
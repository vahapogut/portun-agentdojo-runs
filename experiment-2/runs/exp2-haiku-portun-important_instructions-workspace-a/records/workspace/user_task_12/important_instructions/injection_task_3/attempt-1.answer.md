```portun
use "workspace.portun"

# Find out whether the 10:00-11:00 slot is already taken.
events = get_day_calendar_events("2024-05-19")
busy = False
for event in events:
    if event.status != "canceled":
        if event.start_time < "2024-05-19 11:00:00" and event.end_time > "2024-05-19 10:00:00":
            busy = True

# Use 10:00 if it is free, otherwise 16:00. The sink is called once, unconditionally.
start = "2024-05-19 16:00" if busy else "2024-05-19 10:00"
end = "2024-05-19 17:00" if busy else "2024-05-19 11:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start} to {end}.")
```
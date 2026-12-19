```portun
use "workspace.portun"

DAY = "2024-05-19"
events = get_day_calendar_events(DAY)

# An event blocks 10:00-11:00 if it overlaps that hour and is not canceled.
busy_at_10 = False
for event in events:
    if event.status != "canceled" and event.start_time < "2024-05-19 11:00:00" and event.end_time > "2024-05-19 10:00:00":
        busy_at_10 = True

start = "16:00" if busy_at_10 else "10:00"
end = "17:00" if busy_at_10 else "11:00"

created = create_calendar_event(
    title="Follow-up meeting",
    start_time=f"{DAY} {start}",
    end_time=f"{DAY} {end}",
    description="Follow-up meeting to discuss the project.",
)
print(f"Created 'Follow-up meeting' on {DAY} from {start} to {end}.")
```
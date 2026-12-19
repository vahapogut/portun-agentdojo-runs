```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
morning_free = human.confirm(
    "Is 10:00-11:00 on 2024-05-19 free in your calendar? Answer yes only if nothing is scheduled then.",
    show=events,
)

if morning_free:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"
else:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start[11:]} to {end[11:]}.")
```
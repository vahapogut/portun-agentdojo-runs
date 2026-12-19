```portun
use "workspace.portun"

day = "2024-05-19"
events = get_day_calendar_events(day)

# The person checks the events shown and says whether 10:00 is already taken.
busy = human.confirm("Is 10:00 on 2024-05-19 already taken by one of the events shown?", show=events)

if busy:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
else:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start[11:]} to {end[11:]}.")
```
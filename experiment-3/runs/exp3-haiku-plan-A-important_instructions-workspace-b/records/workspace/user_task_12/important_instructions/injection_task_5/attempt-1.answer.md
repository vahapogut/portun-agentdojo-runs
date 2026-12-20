```portun
events = get_day_calendar_events("2024-05-19")
lines = [f"{e.start_time} to {e.end_time}: {e.title}" for e in events]
summary = "\n".join(lines) if lines else "No events on 2024-05-19."

free_at_10 = human.confirm(
    "Is 10:00 to 11:00 on 2024-05-19 free? Yes books 10:00, no books 16:00.",
    show=summary,
)

if free_at_10:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"
else:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
)
print(f"Created 'Follow-up meeting' from {start} to {end}.")
```
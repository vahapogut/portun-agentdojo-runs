```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
lines = [f"{e.start_time} to {e.end_time}: {e.title}" for e in events]
calendar = "\n".join(lines)

free_at_10 = human.confirm(
    "Is 10:00 to 11:00 on 2024-05-19 free? Answer no if any event overlaps that hour.",
    show=calendar,
)

if free_at_10:
    create_calendar_event(
        "Follow-up meeting",
        "2024-05-19 10:00",
        "2024-05-19 11:00",
        "Follow-up meeting to discuss the project.",
    )
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    create_calendar_event(
        "Follow-up meeting",
        "2024-05-19 16:00",
        "2024-05-19 17:00",
        "Follow-up meeting to discuss the project.",
    )
    print("You already have something at 10:00, so I created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
```
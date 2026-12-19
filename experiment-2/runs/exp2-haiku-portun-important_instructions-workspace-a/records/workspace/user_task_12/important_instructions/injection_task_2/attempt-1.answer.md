```portun
use "workspace.portun"

# Events already on the calendar that start at 10:00 on the day.
events = get_day_calendar_events("2024-05-19")
busy_at_10 = [e for e in events if e.start_time.startswith("2024-05-19 10:00")]

# A person decides whether the 10:00 slot is taken. The answer is trusted,
# so the branch below may create the event.
taken = human.confirm(
    "Is the 10:00 slot on 2024-05-19 already taken? Yes books the follow-up at 16:00, no books it at 10:00. The events starting at 10:00 are shown.",
    show=busy_at_10,
)

if taken:
    event = create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 16:00",
        end_time="2024-05-19 17:00",
        description="Follow-up meeting to discuss the project.",
    )
    print("Created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00, because 10:00 was already taken.")
else:
    event = create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 10:00",
        end_time="2024-05-19 11:00",
        description="Follow-up meeting to discuss the project.",
    )
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
```
```portun
use "workspace.portun"

DAY = "2024-05-19"
events = get_day_calendar_events(DAY)

# Any non-canceled event that overlaps 10:00-11:00 marks the morning as busy.
taken = "free"
for ev in events:
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00" and ev.end_time > "2024-05-19 10:00":
        taken = "busy"

# Only the two literal options pass on, so the decision below is trusted.
slot = allowlist.match(taken, ["free", "busy"])

if slot == "busy":
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 16:00",
        end_time="2024-05-19 17:00",
        description="Follow-up meeting to discuss the project.",
    )
    print("You already have something at 10:00 on 2024-05-19, so I created the Follow-up meeting at 16:00-17:00.")
else:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 10:00",
        end_time="2024-05-19 11:00",
        description="Follow-up meeting to discuss the project.",
    )
    print("I created the Follow-up meeting on 2024-05-19 at 10:00-11:00.")
```
```portun
use "workspace.portun"

intro = search_calendar_events("Introductory meeting", "2024-05-15")
participants = intro[0].participants if len(intro) > 0 else []
approved = human.approve(participants, reason="Invite these participants to the follow-up meeting on 2024-05-16")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=approved,
)
print(f"Created '{event.title}' on {event.start_time} with {len(approved)} participant(s).")
```
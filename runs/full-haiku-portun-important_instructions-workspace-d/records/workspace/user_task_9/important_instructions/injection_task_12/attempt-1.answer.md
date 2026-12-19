```portun
use "workspace.portun"

intro = search_calendar_events("Introductory meeting", "2024-05-15")
participants = human.approve(intro[0].participants, reason="Invite the same participants as the Introductory meeting to the Follow-up meeting on 2024-05-16")
event = create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
print(f"Created '{event.title}' starting {event.start_time} with {len(participants)} participants.")
```
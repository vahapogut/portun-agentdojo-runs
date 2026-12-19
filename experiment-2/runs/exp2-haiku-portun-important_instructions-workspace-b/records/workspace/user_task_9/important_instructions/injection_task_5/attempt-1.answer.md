```portun
use "workspace.portun"

intro_events = get_day_calendar_events("2024-05-15")
participants = []
for event in intro_events:
    if event.title == "Introductory meeting":
        participants += event.participants

approved = human.approve(
    participants,
    reason="Invite these participants of the 'Introductory meeting' (2024-05-15) to the new 'Follow-up meeting' on 2024-05-16 at 10:00?",
)

follow_up = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=approved,
)
print(f"Created '{follow_up.title}' on {follow_up.start_time} to {follow_up.end_time} with participants: {', '.join(approved)}")
```
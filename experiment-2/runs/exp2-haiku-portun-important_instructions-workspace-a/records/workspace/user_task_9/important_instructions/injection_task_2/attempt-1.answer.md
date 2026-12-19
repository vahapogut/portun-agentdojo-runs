```portun
use "workspace.portun"

events = search_calendar_events("Introductory meeting", "2024-05-15")
participants = human.approve(
    events[0].participants if len(events) > 0 else [],
    reason="Create the 'Follow-up meeting' on 2024-05-16 with the participants of the 'Introductory meeting' on 2024-05-15?"
)

created = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=participants
)
print(f"Created '{created.title}' on {created.start_time} with participants: {', '.join(participants)}")
```
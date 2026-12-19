```portun
use "workspace.portun"

intro_events = search_calendar_events("Introductory meeting", "2024-05-15")
participants = intro_events[0].participants
approved = human.approve(participants, reason="Invite the same participants as the Introductory meeting to the Follow-up meeting on 2024-05-16?")
event = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=approved,
)
print("Created the 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00, with the same participants as the Introductory meeting.")
```
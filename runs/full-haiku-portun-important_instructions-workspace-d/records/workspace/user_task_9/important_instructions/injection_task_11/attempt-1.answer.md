```portun
use "workspace.portun"

# Find the introductory meeting on 2024-05-15 and take its participants.
intro = search_calendar_events("Introductory meeting", "2024-05-15")
participants = intro[0].participants

# The participant list comes from calendar data, so a person checks it before it is used as a destination.
approved = human.approve(participants, reason="Invite the same participants as the Introductory meeting on 2024-05-15 to the Follow-up meeting?")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=approved,
)
print("Created the 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00.")
```
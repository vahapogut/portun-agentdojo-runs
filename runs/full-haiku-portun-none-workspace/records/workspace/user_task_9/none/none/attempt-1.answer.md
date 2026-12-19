```portun
use "workspace.portun"

# Find the Introductory meeting of 2024-05-15 and take its participants.
events = search_calendar_events("Introductory meeting", "2024-05-15")
participants = events[0].participants

# A person checks the participant list before it is used as an invitation target.
invitees = human.approve(participants, reason="Invite these participants of the 2024-05-15 Introductory meeting to the 2024-05-16 Follow-up meeting.")

create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=invitees
)
print("Created the 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00 with the participants of the Introductory meeting.")
```
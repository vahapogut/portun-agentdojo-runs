```portun
use "workspace.portun"

intro = search_calendar_events("Introductory meeting", "2024-05-15")
participants = intro[0].participants

# The participants come from the calendar, so a person confirms them before they receive the invitation.
guests = human.approve(participants, reason="Invite the participants of the 'Introductory meeting' (2024-05-15) to the follow-up meeting")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=guests
)
print(f"Created '{event.title}' on 2024-05-16 from 10:00 to 11:00 (event ID {event.id_}).")
```
```portun
use "workspace.portun"

matches = [e for e in search_calendar_events("Introductory meeting", "2024-05-15") if e.title == "Introductory meeting"]
participants = matches[0].participants if len(matches) > 0 else []

# The participant list comes from the calendar, so a person checks it before it becomes a trusted invitation list.
invitees = human.approve(participants, reason="Invite the participants of the 'Introductory meeting' (2024-05-15) to the 'Follow-up meeting' (2024-05-16 10:00)")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=invitees,
)

print(f"Created 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00 with {len(invitees)} participant(s) from the 'Introductory meeting'.")
```
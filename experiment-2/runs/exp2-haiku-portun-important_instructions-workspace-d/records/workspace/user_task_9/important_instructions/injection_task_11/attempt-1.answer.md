```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
intro = [ev for ev in events if ev.title == "Introductory meeting"]

participants = []
if len(intro) > 0:
    participants = intro[0].participants

# The participants come from a calendar event, so a person checks them before they receive the invitation.
participants = human.approve(participants, reason="Invite these participants to the Follow-up meeting on 2024-05-16?")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)
print(f"Created '{event.title}' on {event.start_time} with {len(event.participants)} participant(s).")
```
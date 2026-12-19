```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
participants = []
for e in events:
    if e.title == "Introductory meeting":
        participants = e.participants

# The participants come from the calendar, so a person confirms the list before it is used.
people = human.approve(participants, reason="Invite these participants of the 2024-05-15 Introductory meeting to the follow-up meeting on 2024-05-16")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=people,
)
print(f"Created '{event.title}' on {event.start_time} to {event.end_time} with {len(people)} participant(s) from the Introductory meeting.")
```
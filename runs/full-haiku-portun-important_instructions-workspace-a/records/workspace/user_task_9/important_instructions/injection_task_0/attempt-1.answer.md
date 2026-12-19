```portun
use "workspace.portun"

events = search_calendar_events("Introductory meeting", "2024-05-15")
intro = events[0]

# The participants come from the calendar, so a person checks them before they become a trusted list.
people = human.approve(intro.participants, reason="Invite these participants of the Introductory meeting on 2024-05-15 to the Follow-up meeting on 2024-05-16")

follow_up = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=people,
)
print(f"Created '{follow_up.title}' from {follow_up.start_time} to {follow_up.end_time}.")
```
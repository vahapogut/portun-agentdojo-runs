```portun
use "workspace.portun"

INTRO_TITLE = "Introductory meeting"

# Find the participants of the introductory meeting on 2024-05-15.
intro_events = get_day_calendar_events("2024-05-15")
participants = []
for ev in intro_events:
    if ev.title == INTRO_TITLE:
        participants = ev.participants
        break

# A person checks the invitee list before it is used in the new event.
approved = human.approve(participants, reason="Invite these participants of 'Introductory meeting' (2024-05-15) to the 'Follow-up meeting' on 2024-05-19")

# Show the existing appointments of 2024-05-19 so the person can judge the 10:00 slot.
day_events = get_day_calendar_events("2024-05-19")
busy_lines = []
for ev in day_events:
    busy_lines.append(f"{ev.start_time} - {ev.end_time}: {ev.title}")
busy = "\n".join(busy_lines)

ten_free = human.confirm("Is 10:00-11:00 on 2024-05-19 free? If not, the meeting goes to 16:00-17:00.", show=busy)

if ten_free:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"
else:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=approved,
)
print("Created 'Follow-up meeting' on 2024-05-19 from", start, "to", end, "with", len(approved), "participants.")
```
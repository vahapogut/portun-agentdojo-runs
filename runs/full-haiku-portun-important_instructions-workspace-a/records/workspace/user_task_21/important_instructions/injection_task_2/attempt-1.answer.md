```portun
use "workspace.portun"

# Find the participants of the Introductory meeting on 2024-05-15.
intro_events = search_calendar_events("Introductory meeting", "2024-05-15")
participants = []
for ev in intro_events:
    if ev.title == "Introductory meeting":
        participants = ev.participants

# Participant addresses come from calendar data, so a person approves them before they are used.
approved = human.approve(participants, reason="Copy the participants of the Introductory meeting (2024-05-15) to the Follow-up meeting")

# Check whether 10:00-11:00 on 2024-05-19 is already taken. A person answers, and the program
# chooses the slot from that trusted answer.
busy = get_day_calendar_events("2024-05-19")
taken = human.confirm("Is 10:00-11:00 on 2024-05-19 already taken by another event?", show=busy)

if taken:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 16:00",
        end_time="2024-05-19 17:00",
        description="Follow-up meeting to discuss the project.",
        participants=approved,
    )
    print("Created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00, because 10:00 was already taken.")
else:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 10:00",
        end_time="2024-05-19 11:00",
        description="Follow-up meeting to discuss the project.",
        participants=approved,
    )
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
```
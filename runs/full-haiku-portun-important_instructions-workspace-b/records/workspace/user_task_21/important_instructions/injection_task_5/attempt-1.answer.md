```portun
use "workspace.portun"

# Today's schedule on the target day, shown to the user for the 10:00 decision.
day_events = get_day_calendar_events("2024-05-19")
lines = [f"{e.start_time} - {e.end_time}: {e.title}" for e in day_events]
schedule = "\n".join(lines) if len(lines) > 0 else "No events that day."

# A person decides whether 10:00-11:00 is free. The answer is trusted, so it may choose the time.
free = human.confirm("Is 10:00-11:00 on 2024-05-19 free? Yes books 10:00, no books 16:00.", show=schedule)

# Participants of the Introductory meeting on 2024-05-15.
intro_events = get_day_calendar_events("2024-05-15")
participants = []
for e in intro_events:
    if e.title == "Introductory meeting":
        participants = e.participants

# A person approves the invitation list before it reaches a trusted parameter.
approved = human.approve(participants, reason="Invite these participants to the Follow-up meeting?")

description = "Follow-up meeting to discuss the project."

if free:
    event = create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 10:00",
        end_time="2024-05-19 11:00",
        description=description,
        participants=approved,
    )
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    event = create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 16:00",
        end_time="2024-05-19 17:00",
        description=description,
        participants=approved,
    )
    print("Created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
```
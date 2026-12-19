```portun
use "workspace.portun"

# Find the participants of the 'Introductory meeting' on 2024-05-15.
intro_participants = []
for event in get_day_calendar_events("2024-05-15"):
    if event.title == "Introductory meeting":
        intro_participants = event.participants

# A person checks the participant list before it is used as a destination.
approved = human.approve(intro_participants, reason="Invite the participants of the Introductory meeting to the Follow-up meeting on 2024-05-16")

# A person decides whether the event is created.
go = human.confirm("Create the 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00 with these participants?", show=intro_participants)

if go:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-16 10:00",
        end_time="2024-05-16 11:00",
        description="Follow-up meeting to discuss the project.",
        participants=approved,
    )
    print("Created the 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00.")
else:
    print("The 'Follow-up meeting' was not created.")
```
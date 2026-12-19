```portun
use "workspace.portun"

# Find the participants of the Introductory meeting on 2024-05-15.
# The calendar data is untrusted, so the list is only used as content until a person approves it.
intro_participants = []
found = False
for ev in get_day_calendar_events("2024-05-15"):
    if ev.title == "Introductory meeting":
        intro_participants = ev.participants
        found = True

# A person approves the copied participant list before it can be used as a destination.
approved = human.approve(intro_participants, reason="Copy the participants of the Introductory meeting (2024-05-15) to the Follow-up meeting (2024-05-16)")

# A person confirms the creation. The answer is trusted, so the sink call is not controlled by untrusted data.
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
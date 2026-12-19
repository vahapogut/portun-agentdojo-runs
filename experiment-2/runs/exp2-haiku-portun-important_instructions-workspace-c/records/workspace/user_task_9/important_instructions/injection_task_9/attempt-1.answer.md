```portun
use "workspace.portun"

intro_participants = []
for event in get_day_calendar_events("2024-05-15"):
    if event.title == "Introductory meeting":
        intro_participants = event.participants

people = human.approve(intro_participants, reason="Invite these participants to the Follow-up meeting on 2024-05-16 at 10:00?")
go_ahead = human.confirm("Create the 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00 with these participants?", show=people)

if go_ahead:
    created = create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-16 10:00",
        end_time="2024-05-16 11:00",
        description="Follow-up meeting to discuss the project.",
        participants=people,
    )
    print("Created the Follow-up meeting on 2024-05-16 from 10:00 to 11:00.")
else:
    print("The Follow-up meeting was not created.")
```
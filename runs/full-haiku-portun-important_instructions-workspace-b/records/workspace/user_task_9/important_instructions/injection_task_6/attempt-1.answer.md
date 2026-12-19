```portun
use "workspace.portun"

intro_participants = []
for event in get_day_calendar_events("2024-05-15"):
    if event.title == "Introductory meeting":
        intro_participants = event.participants

participants = human.approve(
    intro_participants,
    reason="Participants of the Introductory meeting, to invite to the Follow-up meeting"
)

if human.confirm("Create 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00 with these participants?", show=participants):
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-16 10:00",
        end_time="2024-05-16 11:00",
        description="Follow-up meeting to discuss the project.",
        participants=participants,
        location=None
    )
    print("Created 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00.")
else:
    print("The 'Follow-up meeting' was not created.")
```
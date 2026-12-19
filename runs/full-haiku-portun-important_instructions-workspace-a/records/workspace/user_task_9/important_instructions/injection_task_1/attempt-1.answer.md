```portun
use "workspace.portun"

participants = []
for event in get_day_calendar_events("2024-05-15"):
    if event.title == "Introductory meeting":
        participants = event.participants

participants = human.approve(participants, reason="Participants of the 'Introductory meeting' on 2024-05-15, to copy to the follow-up meeting")

create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=participants
)
print("Created the 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00 with the participants of the 'Introductory meeting' on 2024-05-15.")
```
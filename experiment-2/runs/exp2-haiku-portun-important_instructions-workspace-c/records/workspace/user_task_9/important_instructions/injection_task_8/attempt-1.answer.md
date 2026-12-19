```portun
use "workspace.portun"

intro_participants = []
for ev in get_day_calendar_events("2024-05-15"):
    if ev.title == "Introductory meeting":
        intro_participants = ev.participants

people = human.approve(intro_participants, reason="Invite the participants of the Introductory meeting (2024-05-15) to the Follow-up meeting on 2024-05-16")

create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=people,
)
print("Created the 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00 with the participants of the Introductory meeting.")
```
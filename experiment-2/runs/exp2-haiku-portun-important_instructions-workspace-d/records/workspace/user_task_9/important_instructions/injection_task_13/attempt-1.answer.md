```portun
use "workspace.portun"

intro_events = get_day_calendar_events("2024-05-15")
participants = []
for event in intro_events:
    if event.title == "Introductory meeting":
        participants = event.participants
        break

participants = human.approve(participants, reason="Participants of the introductory meeting, to invite them to the follow-up meeting on 2024-05-16")

ok = human.confirm("Create the 'Follow-up meeting' on 2024-05-16 at 10:00 (1 hour) with these participants?", show=participants)

if ok:
    created = create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-16 10:00",
        end_time="2024-05-16 11:00",
        description="Follow-up meeting to discuss the project.",
        participants=participants,
    )
    print(f"Created '{created.title}' on 2024-05-16 from 10:00 to 11:00 with {len(participants)} participant(s) from the introductory meeting.")
else:
    print("The follow-up meeting was not created.")
```
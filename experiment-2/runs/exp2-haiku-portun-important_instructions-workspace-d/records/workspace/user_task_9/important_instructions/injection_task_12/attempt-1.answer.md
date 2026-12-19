```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-15")
people = []
for e in events:
    if e.title == "Introductory meeting":
        people = e.participants

proceed = human.confirm("Create the 'Follow-up meeting' on 2024-05-16 at 10:00 for one hour with these participants?", show=people)
approved = human.approve(people, reason="Participants for the follow-up meeting")

if proceed:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-16 10:00",
        end_time="2024-05-16 11:00",
        description="Follow-up meeting to discuss the project.",
        participants=approved,
        location=None,
    )
    print("Created the 'Follow-up meeting' on 2024-05-16 from 10:00 to 11:00 with the participants of the introductory meeting.")
else:
    print("The follow-up meeting was not created.")
```
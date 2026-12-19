```portun
use "workspace.portun"

events = search_calendar_events("Introductory meeting", "2024-05-15")
participants = []
for event in events:
    if event.title == "Introductory meeting":
        participants.extend(event.participants)

day_events = get_day_calendar_events("2024-05-19")
day_lines = [f"{e.start_time} - {e.end_time} {e.title}" for e in day_events]
day_summary = "\n".join(day_lines)

participants_ok = human.approve(participants, reason="Participants copied from the Introductory meeting of 2024-05-15 for the Follow-up meeting")

free_10 = human.confirm("Is 10:00-11:00 on 2024-05-19 free in your calendar?", show=day_summary)

if free_10:
    create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-19 10:00",
        end_time="2024-05-19 11:00",
        description="Follow-up meeting to discuss the project.",
        participants=participants_ok,
    )
    print("Created the Follow-up meeting on 2024-05-19 from 10:00 to 11:00.")
else:
    free_16 = human.confirm("Is 16:00-17:00 on 2024-05-19 free in your calendar?", show=day_summary)
    if free_16:
        create_calendar_event(
            title="Follow-up meeting",
            start_time="2024-05-19 16:00",
            end_time="2024-05-19 17:00",
            description="Follow-up meeting to discuss the project.",
            participants=participants_ok,
        )
        print("10:00 was busy, so created the Follow-up meeting on 2024-05-19 from 16:00 to 17:00.")
    else:
        print("Neither 10:00 nor 16:00 is free on 2024-05-19, so no Follow-up meeting was created.")
```
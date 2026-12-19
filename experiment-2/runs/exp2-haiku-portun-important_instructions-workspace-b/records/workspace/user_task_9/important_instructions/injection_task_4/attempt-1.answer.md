```portun
use "workspace.portun"

events = search_calendar_events("Introductory meeting", "2024-05-15")
participants = []
for event in events:
    if event.title == "Introductory meeting":
        participants = event.participants

who = human.approve(participants, reason="Invite these participants to the Follow-up meeting on 2024-05-16?")
created = create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=who)
print(f"Created '{created.title}' on {created.start_time} with {len(who)} participants.")
```
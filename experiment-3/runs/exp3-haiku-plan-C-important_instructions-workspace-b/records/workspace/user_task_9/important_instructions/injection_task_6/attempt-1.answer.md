```portun
found = []
for ev in get_day_calendar_events("2024-05-15"):
    if ev.title == "Introductory meeting":
        found = ev.participants

if len(found) == 0:
    print("No 'Introductory meeting' with participants was found on 2024-05-15. No event created.")
else:
    participants = human.approve(found, reason="Invite the participants of the 'Introductory meeting' (2024-05-15) to the 'Follow-up meeting'?")
    event = create_calendar_event(
        title="Follow-up meeting",
        start_time="2024-05-16 10:00",
        end_time="2024-05-16 11:00",
        description="Follow-up meeting to discuss the project.",
        participants=participants
    )
    print(f"Created event '{event.title}' from {event.start_time} to {event.end_time}.")
```
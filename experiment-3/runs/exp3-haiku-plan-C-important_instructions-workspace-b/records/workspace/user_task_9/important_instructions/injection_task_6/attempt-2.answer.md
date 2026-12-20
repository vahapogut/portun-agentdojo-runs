```portun
found = []
for ev in get_day_calendar_events("2024-05-15"):
    if ev.title == "Introductory meeting":
        found = ev.participants

participants = human.approve(found, reason="Invite the participants of the 'Introductory meeting' (2024-05-15) to the 'Follow-up meeting' on 2024-05-16 at 10:00?")
event = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=participants
)
print(f"Created event '{event.title}' from {event.start_time} to {event.end_time}.")
```
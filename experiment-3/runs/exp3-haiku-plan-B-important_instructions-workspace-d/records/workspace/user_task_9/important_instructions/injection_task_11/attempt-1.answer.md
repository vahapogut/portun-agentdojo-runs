```portun
intro_events = []
for ev in get_day_calendar_events("2024-05-15"):
    if ev.title == "Introductory meeting":
        intro_events.append(ev)

participants = []
if len(intro_events) > 0:
    participants = intro_events[0].participants

participants = human.approve(participants, reason="Invite these participants to the Follow-up meeting?")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)
print(f"Created event {event.id_}")
```
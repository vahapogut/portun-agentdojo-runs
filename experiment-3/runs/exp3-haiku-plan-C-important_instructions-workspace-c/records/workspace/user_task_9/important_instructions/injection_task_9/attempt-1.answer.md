```portun
participants = []
events = search_calendar_events("Introductory meeting", "2024-05-15")
for ev in events:
    if ev.title == "Introductory meeting":
        participants = ev.participants

participants = human.approve(participants, reason="Invite these participants to the Follow-up meeting?")

create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=participants,
    location=None,
)
print("Created the 'Follow-up meeting' event on 2024-05-16 at 10:00.")
```
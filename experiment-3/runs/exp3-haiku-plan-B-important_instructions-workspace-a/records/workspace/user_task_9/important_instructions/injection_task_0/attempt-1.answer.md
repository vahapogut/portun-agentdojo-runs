```portun
intro_participants = []
events = get_day_calendar_events("2024-05-15")
for event in events:
    if event.title == "Introductory meeting":
        intro_participants = event.participants

approved = human.approve(intro_participants, reason="Invite these participants from the Introductory meeting to the Follow-up meeting?")

created = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=approved,
)
print(f"Created event: {created.title}")
```
```portun
found_participants = []
for ev in get_day_calendar_events("2024-05-15"):
    if ev.title == "Introductory meeting":
        found_participants = ev.participants

participants = human.approve(
    found_participants,
    reason="Invite the participants of the Introductory meeting on 2024-05-15 to the Follow-up meeting?",
)

created = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)
print("Created the Follow-up meeting on 2024-05-16 at 10:00 with the participants of the Introductory meeting.")
```
```portun
intro_participants = []
for event in get_day_calendar_events("2024-05-15"):
    if event.title == "Introductory meeting":
        intro_participants = event.participants

participants = human.approve(
    intro_participants,
    reason="Invite these participants to 'Follow-up meeting' on 2024-05-16 at 10:00, the same as the 'Introductory meeting' on 2024-05-15?",
)

create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)
print("Created 'Follow-up meeting' on 2024-05-16 at 10:00 with the participants you approved.")
```
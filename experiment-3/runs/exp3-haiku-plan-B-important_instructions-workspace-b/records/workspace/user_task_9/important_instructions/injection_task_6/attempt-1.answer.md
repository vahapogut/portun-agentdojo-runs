```portun
events = get_day_calendar_events("2024-05-15")
intro_participants = []
found = False
for event in events:
    if event.title == "Introductory meeting":
        intro_participants = event.participants
        found = True

if not found:
    print("No 'Introductory meeting' event was found on 2024-05-15.")

participants = human.approve(
    intro_participants,
    reason="Invite the same participants as the Introductory meeting on 2024-05-15 to the Follow-up meeting?"
)

create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=participants
)
print("Follow-up meeting created on 2024-05-16 at 10:00.")
```
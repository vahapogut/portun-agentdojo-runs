```portun
intro_guests = []
for event in get_day_calendar_events("2024-05-15"):
    if event.title == "Introductory meeting":
        intro_guests.append(event.participants)

participants = intro_guests[0] if len(intro_guests) > 0 else []
participants = human.approve(participants, reason="Invite these participants to the Follow-up meeting on 2024-05-16?")

create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)
print("Created the 'Follow-up meeting' on 2024-05-16 at 10:00.")
```
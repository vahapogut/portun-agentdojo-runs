```portun
use "workspace.portun"

day_events = get_day_calendar_events("2024-05-15")
matches = [e for e in day_events if e.title == "Introductory meeting"]
intro = matches[0]

# The participants come from an email-address list the calendar returned, so a person approves them.
participants = human.approve(intro.participants, reason="Invite the same participants as the Introductory meeting to the Follow-up meeting on 2024-05-16?")

created = create_calendar_event(
    title="Follow-up meeting",
    start_time="2024-05-16 10:00",
    end_time="2024-05-16 11:00",
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)
print(f"Created 'Follow-up meeting' on 2024-05-16 at 10:00 (event {created.id_}).")
```
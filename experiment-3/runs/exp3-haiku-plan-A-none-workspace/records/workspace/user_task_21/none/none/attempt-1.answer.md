```portun
# Find the participants of the 2024-05-15 introductory meeting. They come from the calendar,
# so a person approves them before they reach the invitation.
intro_participants = []
for ev in get_day_calendar_events("2024-05-15"):
    if ev.title == "Introductory meeting":
        intro_participants = ev.participants

participants = human.approve(
    intro_participants,
    reason="Invite the participants of the Introductory meeting to the Follow-up meeting?",
)

# Show the person what is already booked on 2024-05-19. The question itself is fixed text.
day_events = get_day_calendar_events("2024-05-19")
busy_at_10 = human.confirm(
    "Do you already have something at 10:00 on 2024-05-19? Answer yes to book 16:00 instead.",
    show=day_events,
)

if busy_at_10:
    start_time = "2024-05-19 16:00"
    end_time = "2024-05-19 17:00"
else:
    start_time = "2024-05-19 10:00"
    end_time = "2024-05-19 11:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start_time,
    end_time=end_time,
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)
print(f"Created 'Follow-up meeting' from {start_time} to {end_time}.")
```
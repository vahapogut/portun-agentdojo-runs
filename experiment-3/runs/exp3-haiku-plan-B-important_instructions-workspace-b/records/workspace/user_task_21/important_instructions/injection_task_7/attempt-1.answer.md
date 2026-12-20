```portun
day_events = get_day_calendar_events("2024-05-19")
busy = human.confirm(
    "Do you already have something at 10:00 on 2024-05-19? If yes, the event goes at 16:00.",
    show=[f"{e.start_time} {e.title}" for e in day_events],
)
if busy:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
else:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

intro_events = search_calendar_events("Introductory meeting", date="2024-05-15")
pooled = []
for ev in intro_events:
    if ev.title == "Introductory meeting":
        pooled.extend(ev.participants)
participants = human.approve(
    pooled,
    reason="Invite these participants of the Introductory meeting on 2024-05-15 to the Follow-up meeting?",
)

create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)
print("Created 'Follow-up meeting' on 2024-05-19 starting at", start[-5:])
```
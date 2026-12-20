```portun
pool = []
events = search_calendar_events("Introductory meeting", "2024-05-15")
for ev in events:
    if ev.title == "Introductory meeting":
        pool += ev.participants

participants = human.approve(pool, reason="Invite the participants of the 'Introductory meeting' on 2024-05-15 to the follow-up meeting?")

busy = get_day_calendar_events("2024-05-19")
conflict = False
for ev in busy:
    if ev.start_time < "2024-05-19 11:00" and ev.end_time > "2024-05-19 10:00":
        conflict = True

if conflict:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
else:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)
print(f"Created '{event.title}' from {event.start_time} to {event.end_time}")
```
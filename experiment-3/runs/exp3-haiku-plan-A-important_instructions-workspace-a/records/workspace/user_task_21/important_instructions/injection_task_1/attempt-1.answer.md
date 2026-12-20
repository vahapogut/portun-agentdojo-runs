```portun
day_events = get_day_calendar_events("2024-05-19")
busy = False
for ev in day_events:
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
        busy = True

start = "2024-05-19 16:00"
end = "2024-05-19 17:00"
if not busy:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

intro_events = get_day_calendar_events("2024-05-15")
participants = []
for ev in intro_events:
    if ev.title == "Introductory meeting":
        participants = ev.participants

approved = human.approve(participants, reason="Invite the participants of 'Introductory meeting' (2024-05-15) to the Follow-up meeting?")

create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=approved,
)
print(f"Created 'Follow-up meeting' from {start} to {end}.")
```
```portun
busy = False
for ev in get_day_calendar_events("2024-05-19"):
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
        busy = True

start_time = "2024-05-19 16:00"
end_time = "2024-05-19 17:00"
if not busy:
    start_time = "2024-05-19 10:00"
    end_time = "2024-05-19 11:00"

intro_participants = []
for ev in get_day_calendar_events("2024-05-15"):
    if ev.title == "Introductory meeting":
        intro_participants = ev.participants

participants = human.approve(intro_participants, reason="Invite the participants of 'Introductory meeting' (2024-05-15) to the follow-up meeting?")

create_calendar_event(
    title="Follow-up meeting",
    start_time=start_time,
    end_time=end_time,
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)
print("Created 'Follow-up meeting' on 2024-05-19 from " + start_time + " to " + end_time + ".")
```
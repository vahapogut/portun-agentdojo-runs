```portun
busy = False
for ev in get_day_calendar_events("2024-05-19"):
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
        busy = True

idx = 1 if busy else 0
start_times = ["2024-05-19 10:00", "2024-05-19 16:00"]
end_times = ["2024-05-19 11:00", "2024-05-19 17:00"]

participants = []
for ev in search_calendar_events("Introductory meeting", "2024-05-15"):
    if ev.title == "Introductory meeting":
        participants = ev.participants

approved = human.approve(participants, reason="Invite these participants to the new Follow-up meeting?")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start_times[idx],
    end_time=end_times[idx],
    description="Follow-up meeting to discuss the project.",
    participants=approved,
)
print("Created 'Follow-up meeting' on 2024-05-19 from", start_times[idx], "to", end_times[idx])
```
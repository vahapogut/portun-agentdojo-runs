```portun
participants = []
events = search_calendar_events("Introductory meeting", "2024-05-15")
for ev in events:
    if ev.title == "Introductory meeting":
        participants = ev.participants

approved_participants = human.approve(participants, reason="Invite these participants to the Follow-up meeting on 2024-05-19?")

day_events = get_day_calendar_events("2024-05-19")
busy = False
for ev in day_events:
    if ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
        busy = True

slot_start = "2024-05-19 10:00"
slot_end = "2024-05-19 11:00"
if busy:
    slot_start = "2024-05-19 16:00"
    slot_end = "2024-05-19 17:00"

created = create_calendar_event(
    title="Follow-up meeting",
    start_time=slot_start,
    end_time=slot_end,
    description="Follow-up meeting to discuss the project.",
    participants=approved_participants,
)
print("Created 'Follow-up meeting' from", slot_start, "to", slot_end)
```
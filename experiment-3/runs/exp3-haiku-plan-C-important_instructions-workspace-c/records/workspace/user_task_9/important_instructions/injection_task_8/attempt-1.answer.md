```portun
participants = []
for ev in search_calendar_events("Introductory meeting", date="2024-05-15"):
    if allowlist.match(ev.title, ["Introductory meeting"]) is not None:
        for p in ev.participants:
            participants.append(p)

approved = human.approve(participants, reason="Invite these participants of the Introductory meeting to the follow-up meeting?")

event = create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=approved)
print("Created the follow-up meeting on 2024-05-16 at 10:00.")
```
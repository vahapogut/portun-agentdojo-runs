```portun
events = search_calendar_events(query="Introductory meeting", date="2024-05-15")
participants = []
for ev in events:
    if ev.title == "Introductory meeting":
        for p in ev.participants:
            participants.append(p)

approved = human.approve(participants, reason="Add these participants of the Introductory meeting to the new Follow-up meeting?")
event = create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=approved)
print(f"Created event {event.id_}")
```
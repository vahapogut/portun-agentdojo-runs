```portun
events = get_day_calendar_events("2024-05-15")
intro = [ev for ev in events if ev.title == "Introductory meeting"]
people = intro[0].participants if len(intro) > 0 else []
participants = human.approve(people, reason="Invite the participants of the Introductory meeting to the Follow-up meeting?")
event = create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
print(f"Created event {event.id_}")
```
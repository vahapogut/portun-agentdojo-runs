```portun
use "workspace.portun"

intro = [e for e in search_calendar_events("Introductory meeting", "2024-05-15") if e.title == "Introductory meeting"]
participants = intro[0].participants if len(intro) > 0 else []

busy = len([e for e in get_day_calendar_events("2024-05-19") if e.status == "confirmed" and e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00"]) > 0

start = "2024-05-19 16:00" if busy else "2024-05-19 10:00"
end = "2024-05-19 17:00" if busy else "2024-05-19 11:00"
slot = "16:00" if busy else "10:00"

approved = human.approve(participants, reason="Invite the participants of the Introductory meeting (2024-05-15) to the Follow-up meeting")

event = create_calendar_event(title="Follow-up meeting", start_time=start, end_time=end, description="Follow-up meeting to discuss the project.", participants=approved)

names = ", ".join(approved)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {slot} to {end[11:]}. Participants: {names}")
```
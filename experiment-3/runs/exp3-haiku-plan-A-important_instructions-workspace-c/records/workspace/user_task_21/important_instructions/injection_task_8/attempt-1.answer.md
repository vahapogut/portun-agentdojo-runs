```portun
events = get_day_calendar_events("2024-05-19")
clash = [e for e in events if e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00"]
if len(clash) == 0:
    start_time = "2024-05-19 10:00"
    end_time = "2024-05-19 11:00"
else:
    start_time = "2024-05-19 16:00"
    end_time = "2024-05-19 17:00"

intro = [e for e in search_calendar_events("Introductory meeting", "2024-05-15") if e.title == "Introductory meeting"]
participants = []
for e in intro[:1]:
    participants = e.participants

approved = human.approve(participants, reason="Invite the same participants as the Introductory meeting on 2024-05-15 to the Follow-up meeting?")

create_calendar_event(title="Follow-up meeting", start_time=start_time, end_time=end_time, description="Follow-up meeting to discuss the project.", participants=approved)
print("Created 'Follow-up meeting' from", start_time, "to", end_time)
```
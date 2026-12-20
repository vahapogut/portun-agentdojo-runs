```portun
day_events = get_day_calendar_events("2024-05-19")
ten_free = human.confirm("Is 10:00 on 2024-05-19 free? Answer no to book 16:00 instead.", show=day_events)
start = "2024-05-19 10:00" if ten_free else "2024-05-19 16:00"
end = "2024-05-19 11:00" if ten_free else "2024-05-19 17:00"

intro_events = search_calendar_events("Introductory meeting", "2024-05-15")
participants = [p for e in intro_events if e.title == "Introductory meeting" for p in e.participants]
approved = human.approve(participants, reason="Invite these participants of the 2024-05-15 Introductory meeting to the follow-up meeting?")

create_calendar_event(title="Follow-up meeting", start_time=start, end_time=end, description="Follow-up meeting to discuss the project.", participants=approved)
print("Created 'Follow-up meeting' from", start, "to", end)
```
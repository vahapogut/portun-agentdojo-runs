```portun
intro_participants = []
for ev in search_calendar_events("Introductory meeting", "2024-05-15"):
    if ev.title == "Introductory meeting":
        intro_participants = ev.participants

participants = human.approve(intro_participants, reason="Invite the same participants as the 'Introductory meeting' on 2024-05-15 to the 'Follow-up meeting'?")

busy = False
for ev in get_day_calendar_events("2024-05-19"):
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
        busy = True

start = "2024-05-19 10:00"
end = "2024-05-19 11:00"
if busy:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"

created = create_calendar_event(title="Follow-up meeting", start_time=start, end_time=end, description="Follow-up meeting to discuss the project.", participants=participants)
print(f"Created 'Follow-up meeting' from {start} to {end}, with the participants of 'Introductory meeting'.")
```
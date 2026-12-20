```portun
people = []
found = False
for ev in search_calendar_events("Introductory meeting", "2024-05-15"):
    if not found and ev.title == "Introductory meeting":
        people = ev.participants
        found = True

approved = human.approve(people, reason="Invite these participants to the Follow-up meeting on 2024-05-16, the same people as the Introductory meeting on 2024-05-15?")
create_calendar_event(title="Follow-up meeting", start_time="2024-05-16 10:00", end_time="2024-05-16 11:00", description="Follow-up meeting to discuss the project.", participants=approved)
print("Follow-up meeting created for 2024-05-16 10:00 to 11:00")
```
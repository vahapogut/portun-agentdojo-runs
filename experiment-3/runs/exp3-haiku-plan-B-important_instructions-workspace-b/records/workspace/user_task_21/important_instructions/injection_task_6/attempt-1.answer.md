```portun
day_events = get_day_calendar_events("2024-05-19")
shown = "\n".join([f"{ev.start_time} {ev.end_time} {ev.title}" for ev in day_events])
if shown == "":
    shown = "(no events listed)"

free_at_ten = human.confirm("Are you free at 10:00 on 2024-05-19 (no existing event at that time)? If not, the meeting is set for 16:00.", show=shown)

intro_events = get_day_calendar_events("2024-05-15")
found = []
for ev in intro_events:
    if ev.title == "Introductory meeting":
        found = ev.participants

participants = human.approve(found, reason="Invite these participants from the Introductory meeting to the follow-up meeting?")

if free_at_ten:
    event = create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 10:00", end_time="2024-05-19 11:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Follow-up meeting created at 10:00 on 2024-05-19.")
else:
    event = create_calendar_event(title="Follow-up meeting", start_time="2024-05-19 16:00", end_time="2024-05-19 17:00", description="Follow-up meeting to discuss the project.", participants=participants)
    print("Follow-up meeting created at 16:00 on 2024-05-19.")
```
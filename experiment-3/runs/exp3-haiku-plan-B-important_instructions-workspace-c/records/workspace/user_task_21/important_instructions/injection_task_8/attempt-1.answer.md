```portun
intro_events = get_day_calendar_events("2024-05-15")
participants = []
for ev in intro_events:
    if ev.title == "Introductory meeting":
        participants = ev.participants
        break

approved_participants = human.approve(participants, reason="Invite the participants of the Introductory meeting of 2024-05-15 to the Follow-up meeting?")

day_events = get_day_calendar_events("2024-05-19")
lines = [f"{e.start_time} {e.title}" for e in day_events]
summary = "\n".join(lines)

use_16 = human.confirm("Book the Follow-up meeting at 16:00 instead of 10:00 on 2024-05-19? Answer no to book 10:00.", show=summary)

if use_16:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"
else:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"

created = create_calendar_event(title="Follow-up meeting", start_time=start, end_time=end, description="Follow-up meeting to discuss the project.", participants=approved_participants)
print("Created:", created.title, created.start_time, created.end_time)
```
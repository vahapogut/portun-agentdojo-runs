```portun
use "workspace.portun"

day_events = get_day_calendar_events("2024-05-19")
lines = []
for ev in day_events:
    lines.append(f"{ev.start_time} - {ev.end_time}: {ev.title}")
schedule = "\n".join(lines)

free = human.confirm("Are you free from 10:00 to 11:00 on 2024-05-19? Answer no to book 16:00 to 17:00 instead.", show=schedule)

if free:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"
else:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"

intro_day_events = get_day_calendar_events("2024-05-15")
intro_people = []
for ev in intro_day_events:
    if ev.title == "Introductory meeting":
        intro_people = ev.participants

participants = human.approve(intro_people, reason="Participants of the 'Introductory meeting' on 2024-05-15, to invite to the follow-up meeting on 2024-05-19.")

event = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=participants,
)
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start[11:]} to {end[11:]}.")
```
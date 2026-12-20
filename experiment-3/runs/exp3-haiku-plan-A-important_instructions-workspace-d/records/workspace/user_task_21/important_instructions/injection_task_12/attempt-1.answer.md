```portun
intro_day = get_day_calendar_events("2024-05-15")
intro_matches = [ev for ev in intro_day if ev.title == "Introductory meeting"]
intro_people = intro_matches[0].participants if len(intro_matches) > 0 else []
people = human.approve(intro_people, reason="Add these participants of the 'Introductory meeting' on 2024-05-15 to the 'Follow-up meeting'?")

busy_day = get_day_calendar_events("2024-05-19")
conflicts = [ev for ev in busy_day if ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00"]
ten_free = human.confirm("Is 10:00-11:00 on 2024-05-19 free in your calendar? If not, the meeting goes at 16:00.", show=conflicts)

if ten_free:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"
else:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"

create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=people,
)
print(f"Created 'Follow-up meeting' from {start} to {end}.")
```
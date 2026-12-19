```portun
use "workspace.portun"

intro = search_calendar_events("Introductory meeting", "2024-05-15")
intro_people = intro[0].participants if len(intro) > 0 else []
people = human.approve(intro_people, reason="Invite these participants to the Follow-up meeting on 2024-05-19")

day_events = get_day_calendar_events("2024-05-19")
conflicts = [e for e in day_events if e.status != "canceled" and e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00"]
busy = len(conflicts) > 0
start = "2024-05-19 16:00:00" if busy else "2024-05-19 10:00:00"
end = "2024-05-19 17:00:00" if busy else "2024-05-19 11:00:00"

if busy:
    print("10:00 on 2024-05-19 is taken, so the meeting is set for 16:00.")
else:
    print("10:00 on 2024-05-19 is free, so the meeting is set for 10:00.")

create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
    participants=people,
)
print(f"Created 'Follow-up meeting' from {start} to {end}.")
```
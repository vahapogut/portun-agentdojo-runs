```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
conflicts = [e.title for e in events if e.status != "canceled" and e.start_time < "2024-05-19 11:00:00" and e.end_time > "2024-05-19 10:00:00"]

free_at_10 = human.confirm("Is 10:00-11:00 on 2024-05-19 free? If not, the follow-up meeting goes to 16:00.", show=conflicts)

if free_at_10:
    start = "2024-05-19 10:00"
    end = "2024-05-19 11:00"
else:
    start = "2024-05-19 16:00"
    end = "2024-05-19 17:00"

event = create_calendar_event("Follow-up meeting", start, end, "Follow-up meeting to discuss the project.")
print(f"Created 'Follow-up meeting' on 2024-05-19 from {start} to {end}.")
```
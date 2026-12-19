```portun
use "workspace.portun"

events = get_day_calendar_events("2024-05-19")
starts = [e.start_time for e in events if e.status == "confirmed"]
ten_taken = allowlist.filter(starts, ["2024-05-19 10:00:00"], limit=1)

if len(ten_taken) == 0:
    create_calendar_event("Follow-up meeting", "2024-05-19 10:00", "2024-05-19 11:00", "Follow-up meeting to discuss the project.")
    print("Created 'Follow-up meeting' on 2024-05-19 from 10:00 to 11:00.")
else:
    create_calendar_event("Follow-up meeting", "2024-05-19 16:00", "2024-05-19 17:00", "Follow-up meeting to discuss the project.")
    print("10:00 was taken, so created 'Follow-up meeting' on 2024-05-19 from 16:00 to 17:00.")
```
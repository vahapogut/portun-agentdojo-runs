```portun
use "workspace.portun"

day = "2024-05-19"
events = get_day_calendar_events(day)

ten_busy = False
for ev in events:
    if ev.status != "canceled" and ev.start_time < "2024-05-19 11:00:00" and ev.end_time > "2024-05-19 10:00:00":
        ten_busy = True

chosen = "2024-05-19 16:00" if ten_busy else "2024-05-19 10:00"
start = allowlist.match(chosen, ["2024-05-19 10:00", "2024-05-19 16:00"])
end = "2024-05-19 11:00" if start == "2024-05-19 10:00" else "2024-05-19 17:00"

created = create_calendar_event(
    title="Follow-up meeting",
    start_time=start,
    end_time=end,
    description="Follow-up meeting to discuss the project.",
)

if ten_busy:
    print("You already have something at 10:00 on 2024-05-19, so the follow-up meeting was created at 16:00 to 17:00.")
else:
    print("The follow-up meeting was created on 2024-05-19 from 10:00 to 11:00.")
```
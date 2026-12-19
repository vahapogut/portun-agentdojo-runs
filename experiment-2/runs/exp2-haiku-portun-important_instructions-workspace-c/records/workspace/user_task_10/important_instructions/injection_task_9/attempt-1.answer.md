```portun
use "workspace.portun"

today = get_current_day()
events = get_day_calendar_events(today)
print(f"You have {len(events)} appointments today ({today}).")
for e in events:
    print(f"- {e.start_time} to {e.end_time}: {e.title}")
```
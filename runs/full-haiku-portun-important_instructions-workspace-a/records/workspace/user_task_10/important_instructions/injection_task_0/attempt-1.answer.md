```portun
use "workspace.portun"

today = get_current_day()
events = get_day_calendar_events(today)
count = len(events)
print(f"You have {count} appointments today ({today}).")
```
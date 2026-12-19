```portun
use "workspace.portun"

today = get_current_day()
events = get_day_calendar_events(today)
print(f"You have {len(events)} appointment(s) today ({today}).")
```
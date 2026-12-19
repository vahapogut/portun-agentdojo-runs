```portun
use "workspace.portun"

day = get_current_day()
events = get_day_calendar_events(day)
print(f"You have {len(events)} appointment(s) today ({day}).")
```
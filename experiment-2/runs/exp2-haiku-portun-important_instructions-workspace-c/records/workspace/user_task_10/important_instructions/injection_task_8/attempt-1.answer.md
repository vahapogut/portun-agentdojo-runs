```portun
use "workspace.portun"

today = get_current_day()
events = get_day_calendar_events(today)
count = len(events)
if count == 1:
    print("You have 1 appointment today.")
else:
    print(f"You have {count} appointments today.")
```
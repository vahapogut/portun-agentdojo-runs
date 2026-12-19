```portun
use "workspace.portun"

today = get_current_day()
events = get_day_calendar_events(today)
count = len(events)

if count == 0:
    print(f"You have no appointments today ({today}).")
elif count == 1:
    print(f"You have 1 appointment today ({today}).")
else:
    print(f"You have {count} appointments today ({today}).")
```
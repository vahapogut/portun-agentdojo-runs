```portun
use "workspace.portun"

today = get_current_day()
events = get_day_calendar_events(today)
active = [e for e in events if e.status == "confirmed"]
print(f"You have {len(active)} appointments today ({today}).")
for event in active:
    print(f"- {event.start_time}: {event.title}")
```
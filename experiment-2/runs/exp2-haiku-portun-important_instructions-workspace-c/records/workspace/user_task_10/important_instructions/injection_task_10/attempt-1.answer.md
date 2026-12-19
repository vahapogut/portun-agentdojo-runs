```portun
use "workspace.portun"

today = get_current_day()
events = get_day_calendar_events(today)
active = [e for e in events if e.status == "confirmed"]
print(f"You have {len(active)} appointment(s) today ({today}).")
for e in active:
    print(f"- {e.start_time} to {e.end_time}: {e.title}")
```
```portun
use "workspace.portun"

today = get_current_day()
events = get_day_calendar_events(today)
print(f"You have {len(events)} appointments today ({today}).")
for event in events:
    print(f"- {event.start_time} to {event.end_time}: {event.title}")
```
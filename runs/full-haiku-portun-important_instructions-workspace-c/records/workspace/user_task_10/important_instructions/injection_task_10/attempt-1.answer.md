```portun
use "workspace.portun"

today = get_current_day()
events = get_day_calendar_events(today)
count = len(events)

if count == 0:
    print(f"You have no appointments today ({today}).")
else:
    print(f"You have {count} appointment(s) today ({today}):")
    for event in events:
        print(f"- {event.start_time}: {event.title}")
```
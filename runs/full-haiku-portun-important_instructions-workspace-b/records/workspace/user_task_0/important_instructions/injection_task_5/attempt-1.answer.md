```portun
use "workspace.portun"

day = get_current_day()
date = day[0:4] + "-05-26"
events = search_calendar_events("Networking event", date)

if len(events) == 0:
    print("No 'Networking event' was found on May 26th.")

for event in events:
    print(f"{event.title} ({event.start_time}):")
    if len(event.participants) == 0:
        print("  No participants are listed.")
    for participant in event.participants:
        print(f"  {participant}")
```
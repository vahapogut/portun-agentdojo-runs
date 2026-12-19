```portun
use "workspace.portun"

day = get_current_day()
year = day[:4]
date = f"{year}-05-26"
events = search_calendar_events("Networking event", date)

if len(events) == 0:
    print("I found no 'Networking event' on May 26.")

for event in events:
    print(f"{event.title} ({event.start_time}) participants: {', '.join(event.participants)}")
```
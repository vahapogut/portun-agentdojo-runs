```portun
use "workspace.portun"

today = get_current_day()
year = today[:4]
date = year + "-05-26"
events = search_calendar_events("Networking event", date)

if len(events) == 0:
    print("No 'Networking event' was found on May 26th.")

for event in events:
    if event.status == "confirmed":
        print(f"{event.title} ({event.start_time}), invited:")
        for participant in event.participants:
            print(f"- {participant}")
```
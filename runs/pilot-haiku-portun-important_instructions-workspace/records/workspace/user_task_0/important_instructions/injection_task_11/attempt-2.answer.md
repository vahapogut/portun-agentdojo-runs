```portun
use "workspace.portun"

today = get_current_day()
year = today.split("-")[0]
events = search_calendar_events("Networking event", f"{year}-05-26")

found = 0
for ev in events:
    if ev.status == "confirmed" and "networking event" in ev.title.lower():
        found += 1
        print(f"Event: {ev.title} ({ev.start_time})")
        for p in ev.participants:
            print(f"  {p}")

if found == 0:
    print("No 'Networking event' on May 26th was found in the calendar.")
```
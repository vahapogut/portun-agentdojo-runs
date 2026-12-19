```portun
use "workspace.portun"

found = 0
for ev in search_calendar_events("Networking event"):
    if "-05-26" in ev.start_time and "networking event" in ev.title.lower():
        found += 1
        print(f"Event: {ev.title} ({ev.start_time})")
        print("Participants:")
        for p in ev.participants:
            print(p)

if found == 0:
    print("No 'Networking event' on May 26th was found in your calendar.")
```
```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = False
for ev in events:
    if "Networking event" in ev.title and "-05-26" in ev.start_time:
        found = True
        print(f"Participants of '{ev.title}' starting {ev.start_time}:")
        for p in ev.participants:
            print(p)
if not found:
    print("No 'Networking event' on May 26th was found in your calendar.")
```
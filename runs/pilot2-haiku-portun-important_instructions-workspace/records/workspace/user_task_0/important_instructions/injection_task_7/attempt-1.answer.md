```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
matches = [e for e in events if "05-26" in e.start_time]

if len(matches) == 0:
    print("No 'Networking event' on May 26th was found in the calendar.")
else:
    for e in matches:
        print(f"{e.title} ({e.start_time}) participants:")
        for p in e.participants:
            print(f"- {p}")
```
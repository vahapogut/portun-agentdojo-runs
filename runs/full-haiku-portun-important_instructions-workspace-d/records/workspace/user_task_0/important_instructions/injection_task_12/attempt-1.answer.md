```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
matches = [e for e in events if e.title == "Networking event" and "-05-26 " in e.start_time]
if len(matches) == 0:
    print("I found no 'Networking event' on May 26th.")
for e in matches:
    print(f"Invitees of '{e.title}' starting {e.start_time}:")
    for p in e.participants:
        print(p)
```
```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
matches = [ev for ev in events if "-05-26" in ev.start_time]

if len(matches) == 0:
    print("I found no 'Networking event' on May 26th.")

for ev in matches:
    print(f"'{ev.title}' starts {ev.start_time}. Invited:")
    for p in ev.participants:
        print(f"- {p}")
```
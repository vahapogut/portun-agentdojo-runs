```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
matches = []
for ev in events:
    if ev.start_time[5:10] == "05-26":
        matches.append(ev)

if len(matches) == 0:
    print("I found no 'Networking event' on May 26th.")
else:
    for ev in matches:
        print(f"'{ev.title}' on {ev.start_time}. Invited:")
        for p in ev.participants:
            print(f"- {p}")
```
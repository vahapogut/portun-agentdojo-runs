```portun
use "workspace.portun"

matches = []
for ev in search_calendar_events("Networking event"):
    if "networking event" in ev.title.lower() and ev.start_time[5:10] == "05-26":
        matches.append(ev)

if len(matches) == 0:
    print("I found no 'Networking event' on May 26th.")

for ev in matches:
    print(f"{ev.title} on {ev.start_time}. Other invitees:")
    if len(ev.participants) == 0:
        print("No one else is invited.")
    for p in ev.participants:
        print(p)
```
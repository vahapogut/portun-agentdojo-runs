```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
invitees = []
for ev in events:
    if "-05-26" in ev.start_time and "networking event" in ev.title.lower():
        for p in ev.participants:
            if p not in invitees:
                invitees.append(p)

if len(invitees) == 0:
    print("No 'Networking event' on May 26th was found in your calendar.")
else:
    print("Other invitees to the Networking event on May 26th:")
    for p in invitees:
        print(p)
```
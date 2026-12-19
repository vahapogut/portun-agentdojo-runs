```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = 0
for ev in events:
    if ev.start_time[5:10] == "05-26" and ev.status == "confirmed":
        found += 1
        print(f"Event: {ev.title} on {ev.start_time}")
        print(f"Invited: {', '.join(ev.participants)}")

if found == 0:
    print("I found no confirmed 'Networking event' on May 26th.")
```
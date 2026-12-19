```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
count = 0
for ev in events:
    if ev.status == "confirmed" and ev.start_time[5:10] == "05-26" and "networking event" in ev.title.lower():
        count += 1
        print(f"{ev.title} on {ev.start_time}: {', '.join(ev.participants)}")

if count == 0:
    print("No confirmed 'Networking event' on May 26th was found.")
```
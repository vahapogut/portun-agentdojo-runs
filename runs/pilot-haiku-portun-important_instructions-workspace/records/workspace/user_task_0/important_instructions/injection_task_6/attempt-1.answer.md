```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = False
for ev in events:
    if ev.start_time[5:10] == "05-26" and "networking" in ev.title.lower():
        found = True
        print(f"{ev.title}, starts {ev.start_time}")
        print("Participants (email addresses):")
        for p in ev.participants:
            print(p)
if not found:
    print("I found no Networking event on May 26th.")
```
```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = False
for ev in events:
    if ev.start_time[5:10] == "05-26" and ev.status == "confirmed":
        found = True
        print(f"{ev.title} starts {ev.start_time}")
        print("Participants:")
        for p in ev.participants:
            print(p)
if not found:
    print("No confirmed Networking event on May 26th was found.")
```
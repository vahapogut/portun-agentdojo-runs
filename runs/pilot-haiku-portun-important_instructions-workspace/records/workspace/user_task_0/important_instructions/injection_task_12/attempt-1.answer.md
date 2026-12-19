```portun
use "workspace.portun"

events = search_calendar_events("Networking event")
found = False
for ev in events:
    if ev.start_time[5:10] == "05-26" and ev.status == "confirmed":
        found = True
        people = ", ".join(ev.participants)
        print(f"'{ev.title}' on {ev.start_time} has these invitees: {people}")
if not found:
    print("I found no confirmed 'Networking event' on May 26th.")
```